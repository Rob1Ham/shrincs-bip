"""Check the report tables locally. Pass --diffs to inspect the 16 Git revisions as well."""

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


def check_mcp(index, sizes):
    observed = distinct(records("mcp"), "finding")
    require(len(observed) == 71, "MCP check count")
    additions = observed.keys() - index.keys()
    require(len(additions) == 25, "Post-export records")
    changes = 0
    for key, row in observed.items():
        state = index[key]["state"] if key in index else "absent"
        require(row["export_state"] == state, key)
        require(bool(row["verified_severity"]) == (row["live_state"] == "accepted"), key)
        if key in index:
            require(row["edition"] == index[key]["edition"], key)
            changes += int(state != row["live_state"])
    require(changes == 6, "MCP status changes")

    votes = distinct(records("mcp-reviews"), "review")
    require(len(votes) == 23, "Additional check count")
    for vote, row in votes.items():
        require(vote in observed[row["finding"]]["reviews"].split(","), vote)
    direct = {key for key in additions if observed[key]["match"] == "pin"}
    locations = records("mcp-locations")
    require(len(direct) == 4 and len(locations) == 17, "Additional source count")
    require({r["finding"] for r in locations} == direct, "MCP sources")
    comparisons = (HERE.parent / "refresh.md").read_text(encoding="utf-8").splitlines()
    passages = [line for line in comparisons if line.startswith("| [FND-") and "](#fnd-" in line]
    require(len(passages) == 7, "Manual MCP comparisons")
    for row in locations:
        key = row["finding"]
        path = row["current_path"]
        require(path in sizes, key)
        span = row["checked_lines"]
        require(re.fullmatch(r"\d+(-\d+)?", span), key)
        lines = list(map(int, span.split("-")))
        require(0 < lines[0] <= lines[-1] <= sizes[path], key)
        if row["compared"] in ("same lines", "same file"):
            require(span == row["unchanged_lines"], key)
        else:
            require(not row["unchanged_lines"] and row["compared"] in ("recheck", "file only"), key)
            link = FORK + "/blob/" + BASE + "/" + path + "#L" + span.replace("-", "-L")
            old = row["pinned_path"] + "`" + " " + (row["lines"] or "whole file")
            hits = [line for line in passages if key in line and old in line and "](" + link + ")" in line]
            require(len(hits) == 1, (key, link))
            passages.remove(hits[0])
    require(not passages, "Unused MCP comparisons")
    for key in direct:
        expected = set(filter(None, observed[key]["reviews"].split(",")))
        require(expected == {v for v in votes if votes[v]["finding"] == key}, key)
    print("71 MCP lookups, 23 additional votes and 17 additional source locations")


def check_sources():
    index = distinct(records("index"), "finding")
    scope = distinct(records("screening"), "finding")
    require(len(index) == 2569 and len(scope) == 412, "Index or screening count")
    require({k for k, v in index.items() if v["match"] == "pin"} == scope.keys(), "Source pins")
    selected = {}
    for key, row in scope.items():
        require(all(row[c] == index[key][c] for c in ("state", "edition", "severity")), key)
        require(bool(row["group"]) == (row["state"] == "accepted"), key)
        require(row["link"] == SOURCE + key + "/", key)
        if row["group"] and not row["group"].startswith("X"):
            selected[key] = row["group"]
    require(sum(bool(v["group"]) for v in scope.values()) == 289, "Accepted count")
    require(len(selected) == 95 and len(set(selected.values())) == 46, "Primary assignment")

    votes = distinct(records("reviews"), "review")
    require(len(votes) == 868, "Review count")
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
    require(sum(len(attached[key]) for key in selected) == 180, "Primary votes")
    print("2,569 index entries, 412 direct findings, 868 votes, 95 primary records in 46 questions")

    sizes = {}
    for file in records("files"):
        path = file["current_path"]
        data = ROOT.joinpath(path).read_bytes()
        require(sha256(data).hexdigest() == file["sha256"], path)
        sizes[path] = len(data.splitlines())
        require(sizes[path] == int(file["lines"]), path)
    places = records("locations")
    require(len(places) == 2256 and len(sizes) == 18, "Source comparison count")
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
    require(len(anchors) == 90 and Counter(map(location, anchors)) == changed, "Manual anchors")
    for row in anchors:
        require(selected[row["finding"]] == row["question"], location(row))
        require(0 < int(row["start"]) <= int(row["end"]) <= sizes[row["current_path"]], location(row))
    print("18 base file hashes, 2,256 source locations and 90 revised or whole-file references")
    check_mcp(index, sizes)
    return selected, scope, votes


def changed_lines(head):
    # Never fetch missing objects from a partial clone.
    patch = subprocess.check_output(
        ["git", "--no-lazy-fetch", "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
         "--diff-algorithm=myers", "--indent-heuristic", "--unified=0", "--inter-hunk-context=0",
         BASE, head, "--"], cwd=ROOT, text=True, encoding="utf-8")
    result = set()
    hunks = 0
    added: Counter[int] = Counter()
    removed: Counter[int] = Counter()
    for line in patch.splitlines():
        if line.startswith("--- a/") or line == "--- /dev/null":
            continue
        if line.startswith("+++ b/"):
            path = line[6:]
        elif line.startswith("@@ "):
            hunks += 1
            number = int(line.split(" +", 1)[1].split(" ")[0].split(",")[0])
        elif line.startswith("+"):
            if line[1:].strip():
                result.add((path, number))
                added[hunks] += 1
            number += 1
        elif line.startswith("-") and line[1:].strip():
            removed[hunks] += 1
    require(added.keys() == set(range(1, hunks + 1)), f"Missing replacement lines in {head}")
    require(removed.keys() <= added.keys(), f"Unpaired deletion in {head}")
    return result, hunks, sum(removed.values()), len(removed)


def proposal_line(row):
    position = "#L" + row["start"]
    if row["end"] != row["start"]:
        position += "-L" + row["end"]
    return "](" + FORK + "/blob/" + row["head"] + "/" + row["path"] + position + ")"


def check_proposals(by_head, selected, scope, votes):
    descriptions = json.loads((HERE / "proposals.json").read_text(encoding="utf-8"))
    require(len(descriptions) == 16, "Proposal count")
    primary, qualifiers, findings, reviews = set(), set(), set(), set()
    for rows in by_head.values():
        question = rows[0]["question"]
        draft = rows[0]["draft"]
        url = FORK + "/pull/" + draft
        body = descriptions.pop(url)
        sources = {k for k, q in selected.items() if q == question}
        qualified = {k for k, v in votes.items()
                     if v["finding"] in sources and v["verdict"] != "valid"}
        fids = set(re.findall(r"FND-\d{6}", body))
        rids = set(re.findall(r"REV-\d{6}", body))
        require(sources <= fids and qualified <= rids, question)
        for ids, records_by_id in ((fids, scope), (rids, votes)):
            for key in ids:
                link = "[" + key + "](" + records_by_id[key]["link"] + ")"
                require(link in body, (question, key))
        require(all(votes[k]["finding"] in fids for k in rids), question)
        primary.update(sources)
        qualifiers.update(qualified)
        findings.update(fids)
        reviews.update(rids)

        table = [line for line in body.splitlines() if line.startswith("| [")]
        require(len(table) == len(rows), url)
        for row in rows:
            require((row["draft"], row["question"]) == (draft, question), url)
            hits = [line for line in table if proposal_line(row) in line]
            require(len(hits) == 1, row["comment"])
            table.remove(hits[0])
            note_ids = set(row["findings"].split(","))
            note_votes = set(filter(None, row["reviews"].split(",")))
            require(note_ids <= fids and note_votes <= rids, row["comment"])
            require(any("](" + scope[k]["link"] + ")" in hits[0]
                        for k in note_ids & sources), row["comment"])
            require(all("](" + votes[k]["link"] + ")" in hits[0]
                        for k in note_votes), row["comment"])
    require((len(primary), len(qualifiers)) == (27, 13), "Primary sources in drafts")
    outcomes = Counter(v["verdict"] for v in votes.values() if v["finding"] in primary)
    require(outcomes == {"valid": 48, "valid-narrower": 13}, "Recorded votes on draft topics")
    require((len(findings), len(reviews)) == (41, 37), "Sources in drafts")
    print("16 proposal bodies cite 41 findings and 37 votes, including all 13 qualifying votes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diffs", action="store_true", help="Check local Git objects for the draft heads")
    args = parser.parse_args()
    selected, scope, votes = check_sources()
    comments = distinct(records("changes"), "comment")
    bodies = json.loads((HERE / "notes.json").read_text(encoding="utf-8"))
    require(len(comments) == 65 and bodies.keys() == comments.keys(), "Inline note URLs")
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
        require(proposal_line(row) in entries[0], url)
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
    require(len(by_head) == 16, "Draft count")
    check_proposals(by_head, selected, scope, votes)
    print("16 draft revisions and 65 source notes with matching hashes, ranges and citations")
    if args.diffs:
        count = hunks = removed = replacements = 0
        for head, rows in by_head.items():
            added, blocks, dropped, paired = changed_lines(head)
            hunks += blocks
            removed += dropped
            replacements += paired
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
        require(count == 450, f"Unexpected added line count {count}")
        require((hunks, removed, replacements) == (50, 73, 31), "Unexpected replacement counts")
        print(f"All {count} nonblank added lines in {hunks} hunks covered")
        print(f"All {removed} nonblank removals occur in {replacements} hunks with cited replacements")


if __name__ == "__main__":
    main()
