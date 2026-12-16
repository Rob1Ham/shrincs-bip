"""Check two public depth-one examples and balanced selector boundaries at c0cccc6."""

from hashlib import sha256
from pathlib import Path
from struct import pack
import sys

SOURCE = "c52077fb67f1df92efee6bdbacecb6b286caf2c7f777543a455d9efe2d5010f4"
CASES = (
    ("UXMSS", "0001", "202122232425262728292a2b2c2d2e2f017bd5a63a0ec4689a6e7ab02a58182b1bdea1fee29ab53b1d9f6448969a9750"),
    ("BXMSS", "0101", "202122232425262728292a2b2c2d2e2f017bd5a63a0ec4689a6e7ab02a58182b9ccf51e6f8a6b0737ce2721c8fb130ae"),
)
SEED = bytes(range(48))


def at(height, index, tag, a, b, c, payload):
    address = pack(">BQBIII", height, index, tag, a, b, c)
    return sha256(SEED[32:] + bytes(48) + address + payload).digest()[:16]


def stateless_root():
    # Top XMSS tree at layer four. Reduce its 512 leaves in adjacent pairs.
    nodes = []
    for leaf in range(512):
        tips = []
        for chain in range(35):
            node = at(4, 0, 5, leaf, chain, 0, SEED[:16])
            for step in range(15):
                node = at(4, 0, 0, leaf, chain, step, node)
            tips.append(node)
        nodes.append(at(4, 0, 1, leaf, 0, 0, b"".join(tips)))
    for height in range(1, 10):
        nodes = [at(4, 0, 2, 0, height, i // 2, nodes[i] + nodes[i+1])
                 for i in range(0, len(nodes), 2)]
    return nodes[0]


def stateful_root(shape):
    # The PRF address starts its first payload word with the shape and depth.
    word = int.from_bytes(bytes([shape, 1, 0, 0]), "big")
    leaves = []
    for leaf in (0, 1):
        tips = []
        for chain in range(32):
            node = at(254, leaf, 21, word, chain, 0, SEED[:16])
            for step in range(15):
                node = at(254, leaf, 16, 0, chain, step, node)
            tips.append(node)
        leaves.append(at(254, leaf, 17, 0, 0, 0, b"".join(tips)))
    return at(255, 0, 18, 0, 0, 0, b"".join(leaves))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    source = Path("impl/shrincs.py")
    require(sha256(source.read_bytes()).hexdigest() == SOURCE, "Run from the pinned fork root")
    require(Path("impl/__init__.py").read_bytes() == b"", "Expected empty initializer")
    sys.path.insert(0, str(Path.cwd()))
    from impl import shrincs as ref

    sl = stateless_root()
    print("Test seed", SEED.hex())
    for name, structure_hex, encoded in CASES:
        shape = bytes.fromhex(structure_hex)
        expected = bytes.fromhex(encoded)
        require(SEED[32:] + sl + stateful_root(shape[0]) == expected, f"{name} bottom-up key")
        pair = ref.shrincs_keygen(SEED, shape)
        require(isinstance(pair, tuple) and pair[1] == expected, f"{name} reference key")
        print(name, structure_hex, expected.hex())

    # At balanced depth 32 use only the selector and integer conversion helpers.
    require((ref.BXMSS_MAX_DEPTH, ref.FXMSS_INDEX_BITS) == (32, 32), "Balanced limits")
    structure = bytes.fromhex("0120")
    width = ref.ceildiv(min(32, ref.FXMSS_INDEX_BITS), 8)
    require(width == 4, "Encoded index width")
    for counter, encoded in ((0, "00000000"), (0x01020304, "01020304"), (2**32 - 1, "ffffffff")):
        position = ref.shrincs_sf_leaf_select(structure, counter)
        if position != (counter, 223):
            raise ValueError("Balanced position")
        field = ref.to_bytes(position[0], width)
        require(field.hex() == encoded and ref.from_bytes(field) == counter, "Index bytes")
        print("BXMSS-32 counter", counter, "height", position[1], "index", field.hex())
    require(ref.shrincs_sf_leaf_select(structure, 2**32) is None, "First unavailable slot")
    size = 1 + 16 + width + 2 + ref.WOTS_C_CHAINS_SIZE + 32 * 16
    require(size == 1047, "Stateful size formula")
    print("First unavailable counter", 2**32, "size by formula", size)


if __name__ == "__main__":
    main()
