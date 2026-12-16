"""Check the report tables locally. Pass --diffs to inspect the 15 Git revisions as well."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "c0cccc61c02ab0973f7e33aa88db2a12091b5439"
FORK = "https://github.com/Rob1Ham/shrincs-bip"
SOURCE = "https://shrincs.review/findings/"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def records(name):
    with (HERE / (name + ".tsv")).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def distinct(rows, key):
    table = {row[key]: row for row in rows}
    require(len(table) == len(rows), f"Repeated {key}")
    return table


def check_sources():
    index = distinct(records("index"), "finding")
    scope = distinct(records("screening"), "finding")
    require(len(index) == 2490 and len(scope) == 404, "Index or screening count")
    require({k for k, v in index.items() if v["match"] == "pin"} == scope.keys(), "Source pins")
    selected = {}
    for key, row in scope.items():
        require(all(row[c] == index[key][c] for c in ("state", "edition", "severity")), key)
        require(bool(row["group"]) == (row["state"] == "accepted"), key)
        require(row["link"] == SOURCE + key + "/", key)
        if row["group"] and not row["group"].startswith("X"):
            selected[key] = row["group"]
    require(sum(bool(v["group"]) for v in scope.values()) == 286, "Accepted count")
    require(len(selected) == 94 and len(set(selected.values())) == 45, "Primary assignment")

    votes = distinct(records("reviews"), "review")
    require(len(votes) == 845, "Review count")
    attached = defaultdict(set)
    for review, row in votes.items():
        key = row["finding"]
        require(row["link"] == scope[key]["link"] + "#" + review, review)
        attached[key].add(review)
    lines = (HERE.parent / "evidence.md").read_text(encoding="utf-8").splitlines()
    evidence = [line for line in lines if line.startswith("| [") and "[FND-" in line]
    require(len(evidence) == len(selected), "Evidence size")
    for key, group in selected.items():
        matches = [line for line in evidence if scope[key]["link"] in line]
        require(len(matches) == 1 and matches[0].startswith("| [" + group + "]"), key)
        require(set(re.findall(r"\[(REV-\d+)\]", matches[0])) == attached[key], key)
        require(("No vote recorded" in matches[0]) == (not attached[key]), key)
        for review in attached[key]:
            require("](" + votes[review]["link"] + ")" in matches[0], review)
    require(sum(len(attached[key]) for key in selected) == 177, "Primary votes")
    print("2,490 index entries, 404 direct findings, 845 votes, 94 primary records in 45 questions")

    sizes = {}
    for file in records("files"):
        path = file["current_path"]
        data = ROOT.joinpath(path).read_bytes()
        require(sha256(data).hexdigest() == file["sha256"], path)
        sizes[path] = len(data.splitlines())
        require(sizes[path] == int(file["lines"]), path)
    places = records("locations")
    require(len(places) == 2239 and len(sizes) == 17, "Source comparison count")
    for field, rows in (("locations", places), ("reviews", votes.values())):
        actual = Counter(r["finding"] for r in rows)
        require(actual == Counter({k: int(r[field]) for k, r in scope.items()}), field)

    def location(row):
        return tuple(row[k] for k in ("finding", "pin", "pinned_path", "lines", "current_path"))

    changed: Counter[tuple[str, ...]] = Counter()
    for row in places:
        matched = row["compared"] in ("same lines", "same file")
        require(matched == bool(row["unchanged_lines"]), location(row))
        if matched:
            pair = row["unchanged_lines"].split("-")
            require(0 < int(pair[0]) <= int(pair[-1]) <= sizes[row["current_path"]], location(row))
        elif row["finding"] in selected:
            changed[location(row)] += 1
    anchors = records("anchors")
    require(len(anchors) == 89 and Counter(map(location, anchors)) == changed, "Manual anchors")
    for row in anchors:
        require(selected[row["finding"]] == row["question"], location(row))
        require(0 < int(row["start"]) <= int(row["end"]) <= sizes[row["current_path"]], location(row))
    print("17 base file hashes, 2,239 source locations and 89 revised or whole-file references")
    return selected, scope, votes


def added_lines(head):
    # Never fetch missing objects from a partial clone.
    patch = subprocess.check_output(
        ["git", "--no-lazy-fetch", "diff", "--no-ext-diff", "--no-textconv", "--unified=0",
         BASE, head, "--"], cwd=ROOT, text=True, encoding="utf-8")
    result = set()
    for line in patch.splitlines():
        if line.startswith("+++ b/"):
            path = line[6:]
        elif line.startswith("@@ "):
            number = int(line.split(" +", 1)[1].split(" ")[0].split(",")[0])
        elif line.startswith("+"):
            if line[1:].strip():
                result.add((path, number))
            number += 1
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diffs", action="store_true", help="Check local Git objects for the draft heads")
    args = parser.parse_args()
    selected, scope, votes = check_sources()
    comments = distinct(records("changes"), "comment")
    bodies = json.loads((HERE / "notes.json").read_text(encoding="utf-8"))
    require(len(comments) == 60 and bodies.keys() == comments.keys(), "Inline note URLs")
    index = (HERE.parent / "changes.md").read_text(encoding="utf-8").splitlines()
    by_head = defaultdict(list)
    for url, row in comments.items():
        require(re.fullmatch(r"[0-9a-f]{40}", row["head"]), url)
        require(url.startswith(FORK + "/pull/" + row["draft"] + "#discussion_r"), url)
        require(0 < int(row["thread_start"]) <= int(row["start"]) <= int(row["end"]), url)
        body = bodies[url]
        require(sha256(body.encode("utf-8")).hexdigest() == row["text_sha256"], url)
        entries = [line for line in index if "](" + url + ")" in line]
        require(len(entries) == 1, url)
        position = "#L" + row["start"]
        if row["end"] != row["start"]:
            position += "-L" + row["end"]
        path = FORK + "/blob/" + row["head"] + "/" + row["path"] + position
        require("](" + path + ")" in entries[0], url)
        sources = row["findings"].split(",")
        require(any(selected.get(k) == row["question"] for k in sources), url)
        for prefix, field, table in (("FND", "findings", scope), ("REV", "reviews", votes)):
            cited = dict.fromkeys(re.findall(prefix + r"-\d{6}", body))
            require(",".join(cited) == row[field], url)
            for key in cited:
                link = "](" + table[key]["link"] + ")"
                require(link in body and link in entries[0], (url, key))
        for key in filter(None, row["reviews"].split(",")):
            require(votes[key]["finding"] in sources, url)
        by_head[row["head"]].append(row)
    require(len(by_head) == 15, "Draft count")
    print("15 draft revisions and 60 source notes with matching hashes, ranges and citations")
    if args.diffs:
        count = 0
        for head, rows in by_head.items():
            added = added_lines(head)
            for row in rows:
                path = row["path"]
                first, last = int(row["start"]), int(row["end"])
                thread = int(row["thread_start"])
                if thread < first:
                    lines = subprocess.check_output(
                        ["git", "--no-lazy-fetch", "cat-file", "blob", head + ":" + path],
                        cwd=ROOT).splitlines()
                    require(not any(line.strip() for line in lines[thread-1:first-1]), row["comment"])
                require((path, first) in added and (path, last) in added, row["comment"])
                block = {(path, i) for i in range(first, last + 1)}
                count += len(added & block)
                added -= block
            require(not added, f"Unmapped additions in {head}")
        require(count == 389, f"Unexpected added line count {count}")
        print(f"All {count} nonblank added lines covered")


if __name__ == "__main__":
    main()
