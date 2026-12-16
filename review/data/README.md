# How to check the evidence

[Report](../README.md) · [95 primary records](../evidence.md) · [Changed citations](../drift.md) · [Inline sources](../changes.md)

**Start with one ID.** Search [screening.tsv](screening.tsv) for [FND-005913](https://shrincs.review/findings/FND-005913/). Its group is S1. Open the [current question](../state-and-keys.md#s1), [original source locations](locations.tsv), [specific reviews](reviews.tsv) and [three cited changes](../changes.md#s1). The site's accepted rating describes the report as assessed for its edition. The substantive decision is whether the fork's examples count exhaustion separately.

## Snapshot

The comparison uses the R4 export dated **2026-12-16 11:17:24.003 UTC** and the fork at [`c0cccc61`](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439). The [snapshot table](snapshot.tsv) preserves the record count, byte count and SHA-256 for each of nine exports. Each downloaded file matched its entry in the [public manifest](https://shrincs.review/data/content-manifest.json). The site rotates exports and an older content URL can stop working. The small tables here preserve the selected fields and source IDs independently of that rotation.

| File | What to look up |
| --- | --- |
| [index.tsv](index.tsv) | All 2,569 IDs, site outcomes, verified severity, edition if available and strongest scope match. There were 2,491 full records, 76 withdrawals and two intake entries without full records. |
| [targets.tsv](targets.tsv) | 20 BIP source pins and 81 related target IDs, including 57 specification sections, 23 code locations and one implementation. |
| [screening.tsv](screening.tsv) | All 412 direct findings with live links, grouping, review and location counts and duplicate parent where applicable. A blank group means the site outcome was outside the accepted set. |
| [reviews.tsv](reviews.tsv) | All 868 attached review votes. Each row links to the exact review. Its level is that reviewer's assessment. The counted column comes from the site's outcome data. |
| [locations.tsv](locations.tsv) | All 2,256 direct source citations, including repetitions, the original file and lines, original blob identity and unchanged lines in this fork where available. |
| [anchors.tsv](anchors.tsv) | Reviewed current ranges for all 90 primary locations needing judgment. Read [the reasoning](../drift.md) alongside the table. |
| [files.tsv](files.tsv) | SHA-256 and line count of the 18 files used for the comparison in this fork. |
| [changes.tsv](changes.tsv) | The 65 inline notes with their exact proposal revisions, file ranges, finding IDs, cited reviews and SHA-256 of each UTF-8 comment body with LF line endings. |
| [proposals.json](proposals.json) | The evidence, proposed lines and checks from each of the 16 AI-assisted draft descriptions, read back from the fork and keyed by URL. Excerpts end just before the final attribution and navigation links. |
| [notes.json](notes.json) | Comment text read back from the fork, keyed by the exact thread URL. The checker compares each hash and every cited finding and review with its entry in the [change index](../changes.md). |
| [mcp.tsv](mcp.tsv) | The 71 later finding lookups, with export state, live state, verified severity, vote IDs and observation times. |
| [mcp-reviews.tsv](mcp-reviews.tsv) | The verdicts for 23 additional reviews retrieved by ID, including opposing and narrower votes. |
| [mcp-locations.tsv](mcp-locations.tsv) | The 17 source locations from four direct findings first seen in the later MCP pass. `checked_lines` gives either the exact match in `unchanged_lines` or a [manually checked passage](../refresh.md#matching-the-later-citations). |

In the change table, `start` and `end` delimit the proposed lines cited in the report. `thread_start` gives the first line that GitHub highlights. For [B3 note 3](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404231) this includes two leading blank lines after a follow-up edit. The other 64 ranges agree exactly. All 65 threads were current at readback.

The [read-only MCP service](https://shrincs.review/results.txt) provided a second view. The initial comparison paged through `list_findings` and used `coverage`, `context_pack`, `topic_synthesis` and `finding_web` for the relevant topics. The first report checked 142 IDs, including all 94 primary findings at the time. All 94 agreed on edition, status and verified severity. The next pass checked 71 IDs including the new primary finding, [FND-053029](https://shrincs.review/findings/FND-053029/). The [refresh log](../refresh.md) explains the six subsequent status differences and the records outside this export. The lookups overlap. Keep export and live counts separate.

## How records were selected

Join the finding index and full records on ID. Resolve each cited pin through the pin manifest. Search all subject areas. For each ID, take the first applicable row in this table.

| Match | All | Accepted | Meaning |
| --- | ---: | ---: | --- |
| pin | 412 | 289 | Directly cites the staging source, packaged BIP or both. |
| target | 46 | 25 | Names a BIP pin or one of the related targets without a direct location. |
| protocol | 220 | 31 | Falls under the core protocol topic. |
| mention | 23 | 12 | The title or summary mentions the draft, BIP number, state guide, Python reference or associated file names. |
| other | 1,868 | 1,324 | No preceding match. |
| **Total** | **2,569** | **1,681** | Each ID counts once. |

Among direct findings, 377 cite the staging source alone, 24 cite the packaged BIP alone and 11 cite both. The site's 289 accepted records have 528 reviews. The other outcomes are 82 in review, 20 duplicate, 16 refuted, three awaiting a maintainer decision and two escalated. A duplicate supplies no additional vote for its parent. A pending report can raise a question without establishing the result.

The 95 primary records were selected for a specific question about this fork's text, guide, reference, tests, examples or developer tools. They include 11 medium, 25 low and 59 informational reports. Of these, 34 had no individual review vote recorded. Read site outcomes separately from the 180 attached votes. The [evidence table](../evidence.md) links every vote and flags every narrower, opposing or duplicate vote on those records. Reviews of a different baseline can be both accurate and inapplicable today.

The remaining 194 accepted direct records use six groups. This is a judgment about where each claim belongs. A contextual citation in another question does not change its primary group.

| Group | Count | Why it does not create another proposed change |
| --- | ---: | --- |
| X1 | 3 | Prior changes already address the core point. Examples include [FND-000020](https://shrincs.review/findings/FND-000020/) in the [message-binding warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3391-L3408) and [FND-000030](https://shrincs.review/findings/FND-000030/) and [FND-005955](https://shrincs.review/findings/FND-005955/) in the [storage rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023). |
| X2 | 5 | Earlier assumptions about index widths or depth limits. Retest a surviving question against the [current limits](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L104-L110). |
| X3 | 3 | Separate proof or cost analyses. Their assumptions need to match the statement under review. |
| X4 | 34 | Test design studies. Selected examples inform the boundary controls without turning every experiment into a requirement. |
| X5 | 56 | Tree design, parameter and cost studies. A proposed optimization needs its own model and measurements. |
| X6 | 93 | Other implementations or integrations using this BIP as a comparator. The owning code lies outside this fork. |

An initial cut at 01:44:17 UTC contained 2,468 entries, 401 direct findings and 283 accepted direct findings. The [earlier report](https://github.com/Rob1Ham/shrincs-bip/tree/2a660c9a15fae4bf6511a42607674b66f327e6ad/review) at 03:35:07 UTC included three additional accepted records about external implementations. At 11:17:24 UTC, [FND-031078](https://shrincs.review/findings/FND-031078/) and [FND-047663](https://shrincs.review/findings/FND-047663/) joined X5 and X6, and [FND-053029](https://shrincs.review/findings/FND-053029/) introduced B5. All 94 earlier primary assignments are unchanged. See [the comparison](../refresh.md) for the new material and the reasons for these decisions.

## Matching source lines

R0 staging pins refer to `5a6878a`, R1 and R2 to `4a01ad5`, and R3 and R4 to `aba7b30`. The packaged pins in use refer to `7bfbd44`. The R4 pin named `bip` is for the package. The pin named `bip-src` is for the staging source. Map `bip-XXXX.md` to `SHRINCS.md` and remove the `bip-XXXX/` directory prefix for auxiliary files. The reviewed fork's source lines take precedence.

1. Compare each source blob with its pin identity, using the fork's history and the saved package comparison. For the generated CSV use its SHA-256 fingerprint. The [lineage check](../checks/lineage.md) demonstrates why the historical signature CSV differs.
2. Use one-based inclusive line ranges and retain line endings. Use matching blocks from Python's `difflib.SequenceMatcher` with `autojunk=False`. Carry over a range only if the entire excerpt lies in one matching block and the byte slices agree. Repeated text still warrants checking the enclosing symbol.
3. Across the full table, 76 citations point to identical files, 1,609 matched passages in changed files, 566 need a fresh reading, four name whole files and one cites a generated CSV. A blank unchanged range is intentional. Do not use an approximate line offset as evidence.
4. For the 95 primary findings, 300 of 390 locations matched exactly. All 88 changed locations and both file-only references have [specific alternatives and qualifications](../drift.md). The other groups retain their original citations for inspection.

## Context beyond the index

The 70,412-node archive includes 7,587 reviews and 463 coverage notes. Of 32,778 recorded prior checks, 11,363 cited a BIP pin. The separate archive includes another 343 derived closures. The 47,521-entry task export has 9,384 matches to the pins and targets, including 5,565 with a stale baseline and 139 open at the cut. The 896 topics contained 3,377 distinct follow-up IDs. All were matched through MCP `list_follow_ups`, of which 877 named a related pin or target. These overlapping counts measure discovery work. No programs from finding attachments were run.

## Check the tables offline

Run from the report branch root in a checkout with the original file bytes. The first command checks the saved joins, review links, SHA-256 values of the source files, question assignments and range counts. The second also compares all proposed line ranges with Git diffs. It requires the 16 proposal commits to be present locally and was tested with Git 2.50.1. The checker does not fetch objects, contact a service or modify the checkout.

```sh
python3.13 -B -I -S review/data/verify.py
python3.13 -B -I -S review/data/verify.py --diffs
```

For each draft, the checker requires links in the description to every primary finding, every vote that qualifies it and all finding and review IDs in the inline comments. Each proposed range must have a matching table row and share a primary source with the corresponding note. Three notes give extra context covered elsewhere in the description. [S1](../changes.md#s1) and [T1](../changes.md#t1) mention duplicate reports. [E4](../changes.md#e4) names a separate caching assumption.

The checker also verifies the separate MCP table joins, including the links between reviews and findings. It tests internal consistency. The [source links](screening.tsv) are where to assess individual claims, and [validation notes](../validation.md) describe the experiments in this fork.

With `--diffs`, Git's Myers algorithm and zero context give 50 change blocks across the 16 drafts. Every block includes at least one cited addition. All 450 nonblank added lines fall in the recorded ranges. The 73 nonblank removals occur in 31 of those blocks alongside their replacements. GitHub anchors the explanations on the proposed side of the diff.
