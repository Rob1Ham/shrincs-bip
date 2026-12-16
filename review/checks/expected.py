"""Reproduce the WOTS and FORS test values with only the Python standard library."""

from hashlib import sha256
from struct import pack


def wots():
    # WOTS-TW appends the sum of the distances to the 32 chain tips.
    for message in (bytes.fromhex("ab223cf812822a9d") * 2, bytes(16),
                    b"\xff" * 16, b"\x23" * 16):
        checksum = sum(15 - int(digit, 16) for digit in message.hex())
        print("WOTS-TW", message.hex(), f"{checksum:03x}")

    # WOTS+C uses the first 16 hash bytes as 32 hexadecimal digits.
    prefix = b"\x68" * 16 + bytes(48) + pack(">BQB", 254, 1, 22)
    digest = bytes(32)
    for counter in (28, 65534, 65535):
        preimage = prefix + digest + bytes(8) + pack(">H", counter)
        digits = sha256(preimage).hexdigest()[:32]
        total = sum(int(digit, 16) for digit in digits)
        print("WOTS+C", counter, digits, total, "accept" if total == 240 else "reject")


def fors():
    secret = bytes(range(16))
    public = bytes(range(16, 32))
    digest = bytes(range(239, 256))
    tree, keypair = 0x123456789, 257

    def hash_at(tag, height, index, payload):
        address = pack(">BQBIII", 0, tree, tag, keypair, height, index)
        return sha256(public + bytes(48) + address + payload).digest()[:16]

    # Split the leading 130 digest bits into ten local indexes.
    # The offset of each tree converts these into forest-wide indexes.
    bits = "".join(f"{byte:08b}" for byte in digest)
    positions = [(i << 13) + int(bits[13*i:13*(i+1)], 2) for i in range(10)]
    print("FORS positions", positions)

    # Build the whole forest level by level, collecting the selected
    # preimages and their siblings before each adjacent-pair reduction.
    preimages = [hash_at(6, 0, i, secret) for i in range(10 << 13)]
    paths = [[preimages[i]] for i in positions]
    row = [hash_at(3, 0, i, value) for i, value in enumerate(preimages)]
    for height in range(1, 14):
        for position, path in zip(positions, paths):
            path.append(row[(position >> (height - 1)) ^ 1])
        row = [hash_at(3, height, i // 2, row[i] + row[i + 1])
               for i in range(0, len(row), 2)]

    signature = b"".join(b"".join(path) for path in paths)
    print("FORS signature bytes", len(signature))
    print("FORS signature SHA-256", sha256(signature).hexdigest())
    print("FORS public key", hash_at(4, 0, 0, b"".join(row)).hex())


if __name__ == "__main__":
    wots()
    fors()
