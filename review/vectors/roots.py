"""Reconstruct public roots for the seven pinned examples using public inputs only."""

from hashlib import sha256
import json
from pathlib import Path
from struct import iter_unpack, pack, unpack


FIXTURE_SHA256 = "f79a67488a57adddf0859154ea7a5ab687a3fe6a0f0ee1084552338f01e4036c"


def load_rows(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != FIXTURE_SHA256:
        raise ValueError("Expected the pinned seven-example fixture")
    rows = []
    for label, key in json.loads(raw).items():
        public = unpack(">16s16s16s", bytes.fromhex(key["pubkey"]))
        for counter, record in key["signatures"].items():
            sig = bytes.fromhex(record["signature"])
            if sha256(sig).hexdigest() != record["signature_sha256"]:
                raise ValueError(f"Signature digest mismatch for {label} counter {counter}")
            ctx = bytes.fromhex(record["ctx"])
            prefix = bytes([0, len(ctx)]) + ctx
            message = bytes.fromhex(record["message"])
            rows.append((f"{label} counter {counter}", public, sig, prefix, message))
    return rows


def tagged(seed, address, data):
    return sha256(seed + bytes(48) + pack(">BQBIII", *address) + data).digest()[:16]


def wots_leaf(seed, location, chains, digits):
    # The first four address fields identify the layer, tree, chain type and key.
    layer, tree, kind, key = location
    tips = []
    values = (value for (value,) in iter_unpack("16s", chains))
    for chain, (node, start) in enumerate(zip(values, digits, strict=True)):
        for step in range(start, 15):
            node = tagged(seed, (*location, chain, step), node)
        tips.append(node)
    return tagged(seed, (layer, tree, kind + 1, key, 0, 0), b"".join(tips))


def climb(seed, location, node, index, siblings):
    layer, tree, kind, key = location
    for level, (sibling,) in enumerate(iter_unpack("16s", siblings), 1):
        index, side = divmod(index, 2)
        children = sibling + node if side else node + sibling
        if kind == 18:  # FXMSS addresses the parent by its absolute height and index.
            address = (layer + level, index, kind, 0, 0, 0)
        else:
            address = (layer, tree, kind, key, level, index)
        node = tagged(seed, address, children)
    return node


def stateful(public, sig, prefix, message):
    seed, sl_root, sf_root = public
    height = sig[0]
    depth = 255 - height
    offset = 17 + (min(depth, 32) + 7) // 8
    index = int.from_bytes(sig[17:offset], "big")
    if len(sig) != offset + 2 + 512 + 16 * depth or index >= 1 << depth:
        raise ValueError("Unexpected stateful layout")
    position = pack(">BQ", height, index)
    header = sig[1:17] + seed
    inner = sha256(header + sf_root + position + prefix + sl_root + message).digest()
    digest = sha256(header + inner + position).digest()

    # Grinding uses the ten-byte address prefix and the counter already in the row.
    counter = sig[offset:offset + 2]
    data = seed + bytes(48) + position + bytes([22]) + digest + bytes(8) + counter
    digits = [int(c, 16) for c in sha256(data).hexdigest()[:32]]
    if sum(digits) != 240:
        raise ValueError("Unexpected WOTS+C sum")
    chains_end = offset + 2 + 512
    chains = sig[offset + 2:chains_end]
    leaf = wots_leaf(seed, (height, index, 16, 0), chains, digits)
    return climb(seed, (height, index, 18, 0), leaf, index, sig[chains_end:])


def stateless(public, sig, prefix, message):
    seed, sl_root, sf_root = public
    if len(sig) != 5777:
        raise ValueError("Unexpected stateless layout")
    header = sig[1:17] + seed
    inner = sha256(header + sl_root + prefix + sf_root + message).digest()
    digest = sha256(header + inner + bytes(4)).digest()
    bits = "".join(f"{octet:08b}" for octet in digest[:17])
    tree = int.from_bytes(digest[17:22], "big") % (1 << 36)
    leaf = int.from_bytes(digest[22:24], "big") % 512

    # Each FORS tree contributes one value and 13 siblings, all 16 bytes each.
    fors_end = 17 + 10 * 14 * 16
    roots = []
    for i, (value, siblings) in enumerate(iter_unpack("16s208s", sig[17:fors_end])):
        index = (i << 13) + int(bits[13 * i:13 * (i + 1)], 2)
        location = (0, tree, 3, leaf)
        node = tagged(seed, (*location, 0, index), value)
        roots.append(climb(seed, location, node, index, siblings))
    node = tagged(seed, (0, tree, 4, leaf, 0, 0), b"".join(roots))

    # Read successive nine-bit leaves from the combined 45-bit path.
    path = (tree << 9) | leaf
    # Each layer contributes 35 chains and nine siblings.
    for layer, (chains, siblings) in enumerate(iter_unpack("560s144s", sig[fors_end:])):
        path, leaf = divmod(path, 512)
        digits = [int(c, 16) for c in node.hex()]
        checksum = sum(15 - d for d in digits)
        digits.extend(int(c, 16) for c in f"{checksum:03x}")
        node = wots_leaf(seed, (layer, path, 0, leaf), chains, digits)
        node = climb(seed, (layer, path, 2, 0), node, leaf, siblings)
        print(f"  Layer {layer}  tree {path}  leaf {leaf}  root {node.hex()}")
    return node


def check(path):
    rows = load_rows(path)
    for label, public, sig, prefix, message in rows:
        if sig[0] == 255:
            root = stateless(public, sig, prefix, message)
            expected = public[1]
        else:
            root = stateful(public, sig, prefix, message)
            expected = public[2]
        if root != expected:
            raise ValueError(f"Root mismatch for {label}")
        print(f"{label}  matched {root.hex()}")
    print(f"Matched {len(rows)} public roots")


if __name__ == "__main__":
    check(Path(__file__).with_name("fixtures.json"))
