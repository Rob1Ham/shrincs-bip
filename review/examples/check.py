"""Generate or replay the fork's public DOC samples from a pinned checkout."""

import argparse
import ast
from dataclasses import asdict
from hashlib import sha256, sha512
import json
from pathlib import Path
import re
import sys

SOURCE = "c52077fb67f1df92efee6bdbacecb6b286caf2c7f777543a455d9efe2d5010f4"
EXAMPLES = "4f12bd48c53e0461c194003b8f0c132865f598a17af9e4c6383cd7708c1030d7"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def generate(s, call):
    # Fixed public test material. All stateful calls describe the same single slot.
    seed = sha512(b"SHRINCS DOC examples / public test data").digest()[:48]
    secret, prf, public = seed[:16], seed[16:32], seed[32:]
    shape = bytes([0, 1])
    msg, ctx, opt = b"BIP 363 DOC example", b"DOC", bytes(range(16))
    header = bytes([0, len(ctx)]) + ctx
    sk, pk = call(s.shrincs_keygen, seed, shape)
    require(pk == call(s.shrincs_pubkey_from_seckey, sk), "Public key")
    sl, sf = pk[16:32], pk[32:]
    index, height = call(s.shrincs_sf_leaf_select, shape, 0)
    signature = call(s.shrincs_sign, msg, ctx, sk, 0, None)
    call(s.shrincs_verify, msg, signature, ctx, pk)

    # Reconstruct the complete UXMSS signature and the two-leaf tree.
    frame = header + sl + msg
    r = call(s.PRF_msg_sf, prf, public, height, index, frame)
    digest = call(s.H_msg_sf, r, public, sf, height, index, frame)
    position = (public, height, index)
    count, digits = call(s.wots_c_grind_to_constant_sum, public, digest, height, index)
    mapped = call(s.wots_c_map_digest, public, digest, height, index, count)
    grind = call(s.H_grind, public, s.WotsCGrind(height, index), digest, count)
    require(mapped == digits == [int(x, 16) for x in grind.hex()], "Grinding digits")
    wc = call(s.wots_c_sign, digest, secret, *position, *shape)
    i = next(i for i, d in enumerate(digits) if d > 0)
    start = call(s.PRF, public, secret, s.WotsCPrf(height, index, *shape, i))
    value = call(s.wots_c_chain_iter, start, 0, digits[i], *position, i)
    require(value == wc[2+16*i:2+16*(i+1)], "WOTS+C chain")
    tips = b"".join(s.wots_c_chain_iter(wc[2+16*j:2+16*(j+1)], d, 15, *position, j)
                    for j, d in enumerate(digits))
    key = call(s.T_sf, public, s.WotsCPk(height, index), tips)
    require(key == call(s.wots_c_pubkey_gen, secret, *position, *shape), "WOTS+C key")
    require(key == call(s.wots_c_pubkey_from_sig, wc, digest, *position), "WOTS+C recovery")
    sibling = call(s.fxmss_node, secret, 0, height, public, *shape)
    fx = call(s.fxmss_sign, digest, secret, index, height, public, *shape)
    require(fx == wc + sibling, "FXMSS path")
    require(sf == call(s.H, public, s.FxmssTree(255, 0), sibling + key), "FXMSS root")
    require(sf == call(s.fxmss_pubkey_from_sig, index, height, fx, digest, public), "FXMSS recovery")
    require(signature == bytes([height]) + r + bytes([index]) + fx, "Stateful framing")

    # The stateless component receives the stateful root before the message.
    frame = header + sf + msg
    pad = call(s.xor, prf + bytes(48), b"\x36" * 64)
    inner = call(s.sha256, pad + opt + frame)
    mac = call(s.hmac_sha256, prf, opt + frame)
    outer = s.xor(prf + bytes(48), b"\x5c" * 64)
    require(mac == s.sha256(outer + inner), "HMAC")
    r = call(s.PRF_msg_sl, prf, opt, frame)
    require(r == mac[:16], "Stateless randomizer")
    digest = call(s.H_msg_sl, r, public, sl, frame)
    md, tree, leaf = call(s.slh_dsa_digest_message, r, public, sl, frame)
    require(md == digest[:17], "FORS digest")

    # Recover the forest key and compare it with ten directly computed roots.
    sl_position = (public, 0, tree, leaf)
    first = call(s.base_2b, md, 13, 10)[0]
    preimage = call(s.fors_sk_gen, secret, *sl_position, first)
    node = call(s.fors_node, secret, first, 0, *sl_position)
    require(node == call(s.F, public, s.ForsTree(0, tree, leaf, 0, first), preimage), "FORS leaf")
    fs = call(s.fors_sign, md, secret, *sl_position)
    require(fs[:16] == preimage, "FORS selection")
    key = call(s.fors_pubkey_from_sig, fs, md, *sl_position)
    roots = b"".join(s.fors_node(secret, j, 13, *sl_position) for j in range(10))
    require(key == call(s.T_k, public, s.ForsRoots(0, tree, leaf), roots), "FORS recovery")

    # Use the same first-layer message and address throughout the hypertree trace.
    digits = call(s.wots_tw_message_to_indexes, key)
    require(digits == call(s.wots_tw_message_to_indexes_alt, key), "WOTS-TW mapping")
    tw = call(s.wots_tw_sign, key, secret, *sl_position)
    first_tip = call(s.wots_tw_chain_iter, tw[:16], digits[0], 15, *sl_position, 0)
    tips = first_tip + b"".join(s.wots_tw_chain_iter(tw[16*j:16*(j+1)], digits[j], 15,
                                                   *sl_position, j) for j in range(1, 35))
    tw_key = call(s.T_sl, public, s.WotsTwPk(0, tree, leaf), tips)
    require(tw_key == call(s.wots_tw_pubkey_gen, secret, *sl_position), "WOTS-TW key")
    require(tw_key == call(s.wots_tw_pubkey_from_sig, tw, key, *sl_position), "WOTS-TW recovery")
    require(tw_key == call(s.xmss_node, secret, leaf, 0, public, 0, tree), "XMSS leaf")
    xmss = call(s.xmss_sign, key, secret, leaf, public, 0, tree)
    call(s.xmss_pubkey_from_sig, leaf, xmss, key, public, 0, tree)
    ht = call(s.hypertree_sign, key, secret, public, tree, leaf)
    call(s.hypertree_verify, key, ht, public, tree, leaf, sl)
    require(xmss.startswith(tw) and ht.startswith(xmss), "First hypertree layer")
    body = call(s.slh_dsa_sign, sf + msg, ctx, secret, prf, public, sl, opt)
    call(s.slh_dsa_verify, sf + msg, body, ctx, public, sl)
    require(body == r + fs + ht, "Stateless framing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true", help="Emit regenerated JSON to stdout")
    args = parser.parse_args()
    source = Path("impl/shrincs.py").read_bytes()
    require(sha256(source).hexdigest() == SOURCE, "Run in the pinned fork root")
    require(Path("impl/__init__.py").read_bytes() == b"", "Expected empty initializer")
    sys.path.insert(0, str(Path.cwd()))
    from impl import shrincs as s

    names = re.findall(r"^<!-- DOC START (\w+) -->$", Path("SHRINCS.md").read_text(), re.M)
    defs = {d.name: d for d in ast.parse(source).body if isinstance(d, ast.FunctionDef)}
    require(len(names) == len(set(names)) == 47 and defs.keys() >= set(names), "DOC names")
    addresses = {cls.__name__: cls for cls in s.Address.__subclasses__()}
    records = {}

    def encode(value):
        if isinstance(value, s.Address):
            serialize = getattr(value, "serialize", None)
            if not callable(serialize):
                raise ValueError(f"Expected a concrete address, received {type(value).__name__}")
            encoded = serialize()
            require(isinstance(encoded, bytes) and len(encoded) == 22, "Address encoding")
            return dict(address=type(value).__name__, fields=asdict(value),
                        bytes_hex=encoded.hex())
        if isinstance(value, bytes):
            return dict(bytes_hex=value.hex())
        if isinstance(value, tuple):
            return dict(tuple=[encode(x) for x in value])
        return value

    def decode_input(value):
        if not isinstance(value, dict):
            return value
        if "address" in value:
            return addresses[value["address"]](**value["fields"])
        return bytes.fromhex(value["bytes_hex"])

    def record(fn, *inputs):
        name = fn.__name__
        require(name in names and name not in records, name)
        spec = defs[name]
        if spec.returns is None:
            raise ValueError(f"Missing return annotation for {name}")
        params = {a.arg: encode(x) for a, x in zip(spec.args.args, inputs, strict=True)}
        result = fn(*inputs)
        require(result is not None and result is not False and not isinstance(result, s.Err), name)
        records[name] = dict(declaration=f"({ast.unparse(spec.args)}) -> {ast.unparse(spec.returns)}",
                             inputs=params, output=encode(result))
        return result

    if args.generate:
        generate(s, record)
    else:
        data = Path(__file__).with_name("examples.json").read_bytes()
        require(sha256(data).hexdigest() == EXAMPLES, "Saved examples fingerprint")
        saved = json.loads(data)
        require(list(saved) == names, "Saved DOC names and order")
        for name in names:
            params = saved[name]["inputs"]
            inputs = [decode_input(params[a.arg]) for a in defs[name].args.args]
            record(getattr(s, name), *inputs)
            require(records[name] == saved[name], name)

    ordered = {name: records[name] for name in names}
    data = (json.dumps(ordered, indent=2) + "\n").encode()
    require(sha256(data).hexdigest() == EXAMPLES, "Reconstructed examples fingerprint")

    if args.generate:
        sys.stdout.buffer.write(data)
    else:
        print(f"Replayed {len(records)} positive examples")


if __name__ == "__main__":
    main()
