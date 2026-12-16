"""Reconstruct the 16 drafts locally without changing refs or running the proposed code."""

import argparse
from collections import defaultdict
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "c0cccc61c02ab0973f7e33aa88db2a12091b5439"
MANIFEST = "09da08395031e9dc0d80ef6c51eda41c7311d35328a5c9d52068dec5cbf1cbd0"


def git(*args):
    return subprocess.check_output(["git", "--no-lazy-fetch", *args], cwd=ROOT)


def require(condition, item):
    if not condition:
        raise ValueError(item)


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def combine():
    manifest = HERE / "combined.tsv"
    require(sha256(manifest.read_bytes()).hexdigest() == MANIFEST, "Combined file manifest")
    expected = {row["path"]: row for row in table(manifest)}
    heads: dict[int, tuple[str, str]] = {}
    for row in table(HERE.parent / "data" / "changes.tsv"):
        pair = row["question"], row["head"]
        require(re.fullmatch("[a-f0-9]{40}", pair[1]), pair)
        require(heads.setdefault(int(row["draft"]), pair) == pair, pair)
    require(set(heads) == set(range(2, 17)) | {22}, "Draft numbers")

    versions = defaultdict(list)
    for number in sorted(heads):
        question, head = heads[number]
        patch = git("diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                    "--name-status", BASE, head, "--")
        for line in patch.decode("utf-8").splitlines():
            status, name = line.split("\t")
            require(status in ("A", "M") and name in expected, name)
            versions[name].append((question, git("cat-file", "blob", head + ":" + name)))
    require(versions.keys() == expected.keys(), "Unexpected changed file list")

    result = {}
    with TemporaryDirectory() as scratch:
        left, base, right = [Path(scratch, side) for side in ("left", "base", "right")]
        for name, edits in versions.items():
            require(",".join(q for q, _ in edits) == expected[name]["questions"], name)
            content = edits[0][1]
            if len(edits) > 1:
                base.write_bytes(git("cat-file", "blob", BASE + ":" + name))
                for _, next_edit in edits[1:]:
                    left.write_bytes(content)
                    right.write_bytes(next_edit)
                    content = git("merge-file", "-p", left, base, right)
            require(sha256(content).hexdigest() == expected[name]["sha256"], name)
            result[name] = content
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="Write a copy to a new directory outside this checkout")
    args = parser.parse_args()
    files = combine()
    print(f"All {len(files)} changed files match the combined test run")
    if args.export is not None:
        destination = args.export.resolve()
        require(not destination.is_relative_to(ROOT), "Choose a path outside this checkout")
        archive = git("archive", "--format=tar", BASE)
        destination.mkdir()
        with tarfile.open(fileobj=BytesIO(archive)) as source:
            source.extractall(destination, filter="data")
        for name, content in files.items():
            (destination / name).write_bytes(content)
        print("Wrote a disposable copy to", destination)


if __name__ == "__main__":
    main()
