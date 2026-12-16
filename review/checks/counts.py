"""Independent arithmetic for the wallet, tree budget and performance examples."""

from fractions import Fraction


def blocks(length):
    # SHA-256 padding appends one bit and a 64-bit length before rounding up.
    return (length + 9 + 63) // 64


def state():
    for slots in (1, 4, 255, 256):
        # Smallest b such that 2**b >= slots + 1.
        width = slots.bit_length()
        print("S1", slots, "slot," if slots == 1 else "slots,",
              slots + 1, "states,", width, "bit" if width == 1 else "bits")
    print("S1 packet", 32 * 9 // 8, "bytes for 32 nine-bit records")
    print("S1 proof", ((2**32 // 32) - 1).bit_length(), "sibling hashes")


def expected_attempts():
    # Coefficient of x**240 in (1 + x + ... + x**15)**32.
    counts = [1]
    for _ in range(32):
        new = [0] * (len(counts) + 15)
        for total, count in enumerate(counts):
            for digit in range(16):
                new[total + digit] += count
        counts = new
    return Fraction(16**32, counts[240])


def performance():
    # Reuse the public-seed midstate. Charge one secret derivation and
    # fifteen steps for each chain, then compress all 32 chain tips.
    combine = blocks(22 + 32 * 16)
    leaf = 32 * 16 + combine
    print("E4 leaf", leaf, "compressions")
    for seconds in (1, 60, 3600):
        print("E4 raw leaves", seconds, "s", seconds * 10**9 // leaf)
    for depth in (26, 27):
        size = 2**depth
        print("E4 BXMSS", depth, (size * leaf + size - 1) / 10**9, "s")
    print("E4 depth-26 budget at five slots/s", 2**26 / (5 * 86400), "days")

    # Verification model for a 32-byte input and an empty context.
    stateful = [4 + 1 + 240 + combine + depth for depth in range(1, 256)]
    print("E5 stateful bounds", min(stateful), max(stateful))
    fors_cost = 10 * (1 + 13) + blocks(22 + 10 * 16)
    layer = []
    for checksum in range(481):
        suffix = sum(15 - int(c, 16) for c in f"{checksum:03x}")
        layer.append(checksum + suffix + blocks(22 + 35 * 16) + 9)
    stateless = [4 + fors_cost + 5 * cost for cost in (min(layer), max(layer))]
    print("E5 stateless bounds", *stateless)
    print("E5 upper bound ratio", round(max(stateless) / max(stateful), 2))

    # Uniform positions in the unbalanced tree. Average the number of
    # internal nodes rebuilt for the authentication path over all slots.
    depth = 255
    nodes = Fraction(sum(range(depth)), depth + 1)
    fixed = sum(blocks(n) for n in (107, 73, 75, 32)) + 240 + 32
    print("E5 UXMSS-255 signing mean", round(
        fixed + expected_attempts() + depth * leaf + nodes
    ))
    print("E5 UXMSS-255 stateful key generation", (depth + 1) * leaf + depth)


if __name__ == "__main__":
    state()
    performance()
