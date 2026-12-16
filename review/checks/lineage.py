"""Reproduce the six positive signing rows and trace their byte layout without writing files."""

import argparse
import csv
from hashlib import sha256
from io import StringIO
from itertools import combinations
from pathlib import Path
from struct import pack
import sys

R1 = "d63891b6bbc7076b8e7b2b7e8c8e6a8ed346d45f1b2f77c2d37f49a9e21c364a"
CURRENT = "7db1e21015b7bba6b8b70dc9e547038472ef9c86644086ffaf93d5c8154cd279"
KEYS = "bb95274a3fdcca72c7743fe0f4336827e62bab92f8a048320edacfc0548f672a"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def csv_bytes(rows):
    stream = StringIO(newline="")
    csv.writer(stream).writerows(rows)
    return stream.getvalue().encode("ascii")


def generate():
    # Read only the pinned generator's public inputs. Recreate its two CSV files in memory.
    files = {
        "tools/gen_test_vectors.py": "9386a917979e9ea00123247f27ab9ca44c3ccafd72def04de94aff970ab04a2d",
        "impl/shrincs.py": "c52077fb67f1df92efee6bdbacecb6b286caf2c7f777543a455d9efe2d5010f4",
    }
    for name, expected in files.items():
        require(sha256(Path(name).read_bytes()).hexdigest() == expected, name)
    require(Path("impl/__init__.py").read_bytes() == b"", "Expected empty initializer")
    require(not Path("tools/__init__.py").exists(), "Expected tools namespace package")
    sys.path.insert(0, str(Path.cwd()))
    from tools import gen_test_vectors as gen
    from impl import shrincs

    keys = [["seed", "structure", "seckey", "pubkey"]]
    for item in gen.KEYGEN_TEST_VEC_INPUTS:
        seed = sha256(item.seed + b"1").digest() + sha256(item.seed + b"2").digest()[:16]
        shape = bytes([item.balanced, item.depth])
        pair = shrincs.shrincs_keygen(seed, shape)
        if isinstance(pair, shrincs.Err):
            raise ValueError(f"Key generation rejected shape {shape.hex()}")
        sk, pk = pair
        keys.append([v.hex() for v in (seed, shape, sk, pk)])
    rows = [["seckey", "pubkey", "message", "ctx", "opt_rand", "state_ctr", "signature"]]
    for example in gen.SIGNATURES_VALID_TEST_VEC_INPUTS:
        sk = example.seckey
        pk = shrincs.shrincs_pubkey_from_seckey(sk)
        sig = shrincs.shrincs_sign(example.message, example.ctx, sk, example.state_ctr, example.opt_rand)
        if not isinstance(sig, bytes):
            raise ValueError("Signing rejected a positive example")
        require(shrincs.shrincs_verify(example.message, sig, example.ctx, pk), "Positive example")
        counter = "" if example.state_ctr is None else str(example.state_ctr)
        rows.append([sk.hex(), pk.hex(), example.message.hex(), example.ctx.hex(),
                     (example.opt_rand or b"").hex(), counter, sig.hex()])
    return csv_bytes(keys), csv_bytes(rows)


def stateless(pk, message, sig):
    # The fourth row has an empty context. Reconstruct its public root with SHA-256 alone.
    public, sl, sf = pk[:16], pk[16:32], pk[32:]
    r = sig[1:17]
    inner = sha256(r + public + sl + bytes(2) + sf + message).digest()
    digest = sha256(r + public + inner + bytes(4)).digest()
    require(digest[17:24].hex() == "8c36ec822e0614", "Raw tree and leaf bytes")
    tree = int.from_bytes(digest[17:22], "big") & ((1 << 36) - 1)
    leaf = int.from_bytes(digest[22:24], "big") & 511
    layer = 0

    def at(tag, keypair, a, b, data):
        address = pack(">BQBIII", layer, tree, tag, keypair, a, b)
        return sha256(public + bytes(48) + address + data).digest()[:16]

    def ascend(node, index, path, tag, keypair):
        for offset in range(0, len(path), 16):
            sibling = path[offset:offset+16]
            pair = sibling + node if index & 1 else node + sibling
            index >>= 1
            node = at(tag, keypair, 1 + offset // 16, index, pair)
        return node

    bits = "".join(f"{byte:08b}" for byte in digest[:17])
    roots = []
    for i in range(10):
        index = (i << 13) + int(bits[13*i:13*(i+1)], 2)
        part = sig[17+224*i:17+224*(i+1)]
        node = at(3, leaf, 0, index, part[:16])
        roots.append(ascend(node, index, part[16:], 3, leaf))
    value = at(4, leaf, 0, 0, b"".join(roots))
    messages = []
    print("layer tree leaf WOTS-TW-message checksum")
    for layer in range(5):
        messages.append(value)
        checksum = 480 - sum(int(x, 16) for x in value.hex())
        print(layer, hex(tree), leaf, value.hex(), checksum)
        require(((checksum >> 5) ^ (checksum >> 7)) & 1 == 0, "Checksum bits 5 and 7")
        part = sig[2257+704*layer:2257+704*(layer+1)]
        tips = []
        for chain, digit in enumerate(value.hex() + f"{checksum:03x}"):
            node = part[16*chain:16*(chain+1)]
            for step in range(int(digit, 16), 15):
                node = at(0, leaf, chain, step, node)
            tips.append(node)
        node = at(1, leaf, 0, 0, b"".join(tips))
        value = ascend(node, leaf, part[560:], 2, 0)
        leaf, tree = tree & 511, tree >> 9
    require(value == sl, "Stateless root")

    def contribution(byte):
        return 30 - (byte >> 4) - (byte & 15)

    alphabet = set(b"".join(messages))
    pairs = sum(contribution(a) != contribution(b) and all(m.count(a) == m.count(b) for m in messages)
                for a, b in combinations(alphabet, 2))
    require((len(alphabet), pairs) == (68, 285), "Checksum contribution counts")
    print("Stateless root matches. Distinct byte values", len(alphabet), "tied pairs", pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saved", action="store_true", help="Use existing CSVs without importing the fork")
    args = parser.parse_args()
    if args.saved:
        keys = Path("vectors/keygen.csv").read_bytes()
        current = Path("vectors/signatures_valid.csv").read_bytes()
    else:
        keys, current = generate()
    require(sha256(keys).hexdigest() == KEYS, "Current key CSV")
    require(sha256(current).hexdigest() == CURRENT, "Current signature CSV")
    print("Current signature CSV", CURRENT)
    key_rows = {row["seckey"]: i for i, row in enumerate(csv.DictReader(StringIO(keys.decode())), 1)}
    rows = list(csv.reader(StringIO(current.decode())))
    print("row key-row counter index-bytes grind")
    for i, row in enumerate(rows[1:], 1):
        sk, pk, msg, ctx, opt, counter, encoded = row
        sig = bytes.fromhex(encoded)
        key = key_rows.get(sk, "-")
        if sig[0] == 255:
            print(i, key, "stateless")
            continue
        depth = 255 - sig[0]
        end = 17 + (min(depth, 32) + 7) // 8
        print(i, key, counter, sig[17:end].hex(), int.from_bytes(sig[end:end+2], "big"))
        if depth > 32:
            require(i in (5, 6) and depth in (65, 255), "Deep examples")
            row[-1] = (sig[:17] + bytes(4) + sig[17:]).hex()
    require(sha256(csv_bytes(rows)).hexdigest() == R1, "R1 signature CSV")
    print("Restored R1 signature CSV", R1)
    stateless(*(bytes.fromhex(rows[4][i]) for i in (1, 2, 6)))


if __name__ == "__main__":
    main()
