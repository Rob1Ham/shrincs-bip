"""Replay the V6 length controls against the pinned verifier from the fork root."""

from hashlib import sha256
import json
from pathlib import Path
import sys

SOURCE = "c52077fb67f1df92efee6bdbacecb6b286caf2c7f777543a455d9efe2d5010f4"
FIXTURES = "f79a67488a57adddf0859154ea7a5ab687a3fe6a0f0ee1084552338f01e4036c"
ROWS = [("BXMSS-9", 511), ("UXMSS-17", 18)]
FIELDS = ("pubkey_bytes", "signature_bytes", "ctx_bytes")


def checked_bytes(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected file fingerprint for {path}")
    return data


def resize(value, size):
    return value[:size].ljust(size, b"\x00")


def main():
    root = Path.cwd()
    checked_bytes(root / "impl/shrincs.py", SOURCE)
    if (root / "impl/__init__.py").read_bytes() != b"":
        raise ValueError("Expected empty initializer")
    sys.path.insert(0, str(root))
    from impl.shrincs import shrincs_verify

    fixtures = json.loads(checked_bytes(root / "review/vectors/fixtures.json", FIXTURES))
    plan = json.loads(Path(__file__).with_name("controls.json").read_bytes())
    groups = plan["groups"]
    if plan["fixtures_sha256"] != FIXTURES or [(g["key"], g["counter"]) for g in groups] != ROWS:
        raise ValueError("Unexpected fixture selection")

    negatives = []
    for group in groups:
        label, counter = group["key"], group["counter"]
        name = f"{label} counter {counter}"
        key = fixtures[label]
        row = key["signatures"][str(counter)]
        message = bytes.fromhex(row["message"])
        pk, sig, ctx = (bytes.fromhex(v) for v in (key["pubkey"], row["signature"], row["ctx"]))
        size, context = len(sig), len(ctx)
        lengths = [(48, size, context), (47, size, context), (49, size, context),
                   (48, size - 1, context), (48, size + 1, context), (48, 0, context),
                   (48, size, 256)]
        for i, (case, wanted) in enumerate(zip(group["cases"], lengths, strict=True)):
            actual = tuple(case[k] for k in FIELDS)
            if actual != wanted or case["expected"] is not (i == 0):
                raise ValueError(f"Unexpected case {i} for {name}")
            if i == 0:
                if len(pk) != 48 or shrincs_verify(message, sig, ctx, pk) is not True:
                    raise ValueError(f"Original row failed for {name}")
                continue
            p, s, c = actual
            negatives.append((name, actual, message, resize(sig, s), resize(ctx, c), resize(pk, p)))

    # Both original rows must pass before any expected rejection is checked.
    for name, sizes, message, sig, ctx, pk in negatives:
        if shrincs_verify(message, sig, ctx, pk) is not False:
            raise ValueError(f"Expected False for {name} at lengths {sizes}")
    print(f"Verified {len(groups)} original rows and {len(negatives)} expected rejections")


if __name__ == "__main__":
    main()
