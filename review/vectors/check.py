"""Check supplemental positive vectors from the pinned fork root. All keys are public test data."""

import argparse
from hashlib import sha256, sha512
import hmac
import json
from pathlib import Path
from struct import pack
import sys

REFERENCE = "c52077fb67f1df92efee6bdbacecb6b286caf2c7f777543a455d9efe2d5010f4"
FIXTURES = "f79a67488a57adddf0859154ea7a5ab687a3fe6a0f0ee1084552338f01e4036c"
CTX = bytes.fromhex("0080ff")
# State counter, message, context and optional randomness.
Case = tuple[int, bytes, bytes, bytes | None]
CASES: dict[str, tuple[bytes, list[Case]]] = {
    "BXMSS-8": (b"\x01\x08", [
        (0, bytes(range(44)), b"", None),
        (255, bytes(range(45)), b"", None),
    ]),
    "BXMSS-9": (b"\x01\x09", [
        (511, bytes(range(53)), b"", None),
    ]),
    "UXMSS-17": (b"\x00\x11", [
        (8, bytes(range(18)), CTX, None),
        (16, b"g00005217", CTX, None),
        (17, b"g000002334", CTX, None),
        (18, b"stateless case 0058", CTX, bytes(range(16))),
    ]),
}


def require(condition, what):
    if not condition:
        raise ValueError(what)


def stateful(seed, sf, framed, depth, index, sig):
    public = seed[32:]
    height = 255 - depth
    address = pack(">BQ", height, index)
    wire = index.to_bytes((min(depth, 32) + 7) // 8, "big")
    message = public + address + framed
    r = hmac.digest(seed[16:32] + b"\xff" * 48, message, "sha256")[:16]
    inner = r + public + sf + address + framed
    digest = sha256(r + public + sha256(inner).digest() + address).digest()
    prefix = public + bytes(48) + address + b"\x16" + digest + bytes(8)
    for count in range(65536):
        digits = sha256(prefix + pack(">H", count)).hexdigest()[:32]
        if sum(int(d, 16) for d in digits) == 240:
            break
    else:
        raise ValueError("No constant-sum mapping")
    header = bytes([height]) + r + wire + pack(">H", count)
    require(sig.startswith(header), "Stateful header or first grinding count")
    require(len(sig) == len(header) + 512 + 16 * depth, "Stateful size")
    return dict(height=height, index=wire.hex(), grind=count,
                hmac_remainder=len(message) % 64, inner_hash_remainder=len(inner) % 64)


def stateless(ref, seed, sl, sf, msg, ctx, opt, sig):
    public = seed[32:]

    def hashes(message, context, randomness):
        framed = bytes([0, len(context)]) + context + sf + message
        r = hmac.digest(seed[16:32], randomness + framed, "sha256")[:16]
        inner = sha256(r + public + sl + framed).digest()
        digest = sha256(r + public + inner + bytes(4)).digest()
        require(r == ref.PRF_msg_sl(seed[16:32], randomness, framed), "Stateless R")
        require(digest == ref.H_msg_sl(r, public, sl, framed), "Stateless digest")
        return r, digest

    r, digest = hashes(msg, ctx, opt)
    # Three hash-only controls change one input at a time. No extra signatures.
    controls = {}
    for name, inputs in [("shorter_message", (msg[:-1], ctx, opt)),
                         ("empty_context", (msg, b"", opt)),
                         ("public_seed", (msg, ctx, public))]:
        sample_r, sample_digest = hashes(*inputs)
        controls[name] = dict(r=sample_r.hex(), digest=sample_digest.hex())
    tree = int.from_bytes(digest[17:22], "big") & ((1 << 36) - 1)
    leaf = int.from_bytes(digest[22:24], "big") & 511
    require((tree, leaf) == (0xDEBFFF341, 499), "Stateless tree and leaf")
    require(sig.startswith(b"\xff" + r) and len(sig) == 5777, "Stateless header or size")

    def at(tag, a, b, data):
        address = pack(">BQBIII", 0, tree, tag, leaf, a, b)
        return sha256(public + bytes(48) + address + data).digest()[:16]

    # Recover the FORS public key from ten 13-bit selections and the ten paths.
    bits = "".join(f"{x:08b}" for x in digest[:17])
    roots = []
    for i in range(10):
        pos = (i << 13) + int(bits[13*i:13*(i+1)], 2)
        path = sig[17+224*i:17+224*(i+1)]
        node = at(3, 0, pos, path[:16])
        for h in range(1, 14):
            other = path[16*h:16*(h+1)]
            pair = other + node if pos & 1 else node + other
            pos >>= 1
            node = at(3, h, pos, pair)
        roots.append(node)
    key = at(4, 0, 0, b"".join(roots))
    checksum = sum(15 - int(d, 16) for d in key.hex())
    require(checksum == 0x0D3, "First WOTS-TW checksum")

    # Derive the first layer's 35 chain values directly from this test seed.
    for i, digit in enumerate(key.hex() + f"{checksum:03x}"):
        node = at(5, i, 0, seed[:16])
        for j in range(int(digit, 16)):
            node = at(0, i, j, node)
        start = 17 + 2240 + 16*i
        require(node == sig[start:start+16], f"First WOTS-TW chain {i}")
    return dict(digest=digest.hex(), tree=tree, leaf=leaf, fors_key=key.hex(),
                checksum=f"{checksum:03x}", hmac_remainder=(34 + len(ctx) + len(msg)) % 64,
                hash_controls=controls)


def fixtures(ref, saved):
    records = {}
    for label, (structure, cases) in CASES.items():
        seed = sha512(b"BIP 363 supplemental review vectors / " + label.encode()).digest()[:48]
        if saved is None:
            pair = ref.shrincs_keygen(seed, structure)
            require(isinstance(pair, tuple), f"{label} key generation")
            sk, pk = pair
        else:
            sk = bytes.fromhex(saved[label]["seckey"])
            pk = bytes.fromhex(saved[label]["pubkey"])
        sl, sf = pk[16:32], pk[32:]
        require(len(pk) == 48 and pk[:16] == seed[32:], f"{label} public key")
        require(sk == seed + sl + structure + sf, f"{label} secret key")
        rows: dict[str, dict[str, object]] = {}
        records[label] = dict(seed=seed.hex(), structure=structure.hex(),
                              seckey=sk.hex(), pubkey=pk.hex(), signatures=rows)
        for ctr, msg, ctx, opt in cases:
            name = f"{label} counter {ctr}"
            require(str(ctr) not in rows, f"Repeated {name}")
            if saved is None:
                sig = ref.shrincs_sign(msg, ctx, sk, ctr, opt)
                require(isinstance(sig, bytes), f"{name} signing")
            else:
                sig = bytes.fromhex(saved[label]["signatures"][str(ctr)]["signature"])
            require(ref.shrincs_verify(msg, sig, ctx, pk), f"{name} verification")
            shape, limit = structure
            if ctr == (1 << limit if shape else limit + 1):
                fields = stateless(ref, seed, sl, sf, msg, ctx, opt, sig)
            else:
                framed = bytes([0, len(ctx)]) + ctx + sl + msg
                depth = limit if shape else min(ctr + 1, limit)
                index = ctr if shape else int(ctr < limit)
                fields = stateful(seed, sf, framed, depth, index, sig)
            rows[str(ctr)] = dict(message=msg.hex(), ctx=ctx.hex(),
                                  opt_rand=None if opt is None else opt.hex(), checks=fields,
                                  signature_sha256=sha256(sig).hexdigest(), signature=sig.hex())
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regenerate", action="store_true", help="Write checked JSON to stdout")
    args = parser.parse_args()
    impl = Path.cwd() / "impl"
    require(sha256((impl / "shrincs.py").read_bytes()).hexdigest() == REFERENCE,
            "Run from the pinned fork root")
    require((impl / "__init__.py").read_bytes() == b"", "Expected empty initializer")
    sys.path.insert(0, str(impl.parent))
    from impl import shrincs

    raw = None if args.regenerate else Path(__file__).with_name("fixtures.json").read_bytes()
    if raw is not None:
        require(sha256(raw).hexdigest() == FIXTURES, "Saved fixture fingerprint")
    records = fixtures(shrincs, None if raw is None else json.loads(raw))
    encoded = (json.dumps(records, indent=2) + "\n").encode()
    require(sha256(encoded).hexdigest() == FIXTURES, "Reconstructed fixture fingerprint")
    if args.regenerate:
        sys.stdout.buffer.write(encoded)
    else:
        print("Verified 3 key encodings and 7 positive signatures")


if __name__ == "__main__":
    main()
