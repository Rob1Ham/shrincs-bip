# How to check the evidence

[Report](../README.md) · [94 primary records](../evidence.md) · [Changed citations](../drift.md) · [Inline sources](../changes.md)

**Start with one ID.** Search [screening.tsv](screening.tsv) for [FND-005913](https://shrincs.review/findings/FND-005913/). Its group is S1. Open the [current question](../state-and-keys.md#s1), [original source locations](locations.tsv), [specific reviews](reviews.tsv) and [three cited changes](../changes.md#s1). The site's accepted rating describes the report as assessed for its edition. The substantive decision is whether the fork's examples count exhaustion separately.

## Snapshot

The comparison uses the R4 export dated **2026-12-16 03:35:07.047 UTC** and the fork at [`c0cccc61`](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439). The [snapshot table](snapshot.tsv) preserves the record count, byte count and SHA-256 for each of nine exports. Each downloaded file matched its entry in the [public manifest](https://shrincs.review/data/content-manifest.json). The site rotates exports and an older content URL can stop working. The small tables here preserve the selected fields and source IDs independently of that rotation.

| File | What to look up |
| --- | --- |
| [index.tsv](index.tsv) | All 2,490 IDs, site outcomes, verified severity, edition if available and strongest scope match. There were 2,410 full records, 76 withdrawals and four intake entries without full records. |
| [targets.tsv](targets.tsv) | 20 BIP source pins and 81 related target IDs, including 57 specification sections, 23 code locations and one implementation. |
| [screening.tsv](screening.tsv) | All 404 direct findings with live links, grouping, review and location counts and duplicate parent where applicable. A blank group means the site outcome was outside the accepted set. |
| [reviews.tsv](reviews.tsv) | All 845 attached review votes. Each row links to the exact review. Its level is that reviewer's assessment. The counted column comes from the site's outcome data. |
| [locations.tsv](locations.tsv) | All 2,239 direct source citations, including repetitions, the original file and lines, original blob identity and unchanged lines in this fork where available. |
| [anchors.tsv](anchors.tsv) | Reviewed current ranges for all 89 primary locations needing judgment. Read [the reasoning](../drift.md) alongside the table. |
| [files.tsv](files.tsv) | SHA-256 and line count of the 17 files used for the comparison in this fork. |
| [changes.tsv](changes.tsv) | The 60 inline notes with their exact proposal revisions, file ranges, finding IDs, cited reviews and SHA-256 of each UTF-8 comment body with LF line endings. |
| [notes.json](notes.json) | Comment text read back from the fork, keyed by the exact thread URL. The checker compares each hash and every cited finding and review with its entry in the [change index](../changes.md). |

In the change table, `start` and `end` delimit the proposed lines cited in the report. `thread_start` gives the first line that GitHub highlights. For [B3 note 3](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404231) this includes two leading blank lines after a follow-up edit. The other 59 ranges agree exactly. All 60 threads were current at readback.

The [read-only MCP service](https://shrincs.review/results.txt) provided a second view. The initial comparison paged through `list_findings` and used `coverage`, `context_pack`, `topic_synthesis` and `finding_web` for the relevant topics. Later `get` lookups checked 142 IDs, including all 94 primary findings, against the saved records. All 94 agreed on edition, status and verified severity. Live outcomes can move during a scan. Keep each export together and compare by ID.

## How records were selected

Join the finding index and full records on ID. Resolve each cited pin through the pin manifest. Search all subject areas. For each ID, take the first applicable row in this table.

| Match | All | Accepted | Meaning |
| --- | ---: | ---: | --- |
| pin | 404 | 286 | Directly cites the staging source, packaged BIP or both. |
| target | 44 | 25 | Names a BIP pin or one of the related targets without a direct location. |
| protocol | 195 | 27 | Falls under the core protocol topic. |
| mention | 23 | 12 | The title or summary mentions the draft, BIP number, state guide, Python reference or associated file names. |
| other | 1,824 | 1,284 | No preceding match. |
| **Total** | **2,490** | **1,634** | Each ID counts once. |

Among direct findings, 374 cite the staging source alone, 20 cite the packaged BIP alone and 10 cite both. The site's 286 accepted records have 516 reviews. The other outcomes are 80 in review, 19 duplicate, 15 refuted, three awaiting a maintainer decision and one escalated. These can clarify scope or objections. A duplicate adds no new vote to the original. A pending report supplies no disposition.

The 94 primary records were selected for a specific question about this fork's text, guide, reference, tests, examples or developer tools. They include 11 medium, 25 low and 58 informational reports. Of these, 34 had no individual review vote recorded. Read site outcomes separately from the 177 attached votes. The [evidence table](../evidence.md) flags every narrower, opposing or duplicate vote on those records. Reviews of a different baseline can be both accurate and inapplicable today.

The remaining 192 accepted direct records use six groups. This is a judgment about where each claim belongs. A contextual citation in another question does not change its primary group.

| Group | Count | Why it does not create another proposed change |
| --- | ---: | --- |
| X1 | 3 | Prior changes already address the core point. Examples include [FND-000020](https://shrincs.review/findings/FND-000020/) in the [message-binding warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3391-L3408) and [FND-000030](https://shrincs.review/findings/FND-000030/) and [FND-005955](https://shrincs.review/findings/FND-005955/) in the [storage rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023). |
| X2 | 5 | Earlier assumptions about index widths or depth limits. Retest a surviving question against the [current limits](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L104-L110). |
| X3 | 3 | Separate proof or cost analyses. Their assumptions need to match the statement under review. |
| X4 | 34 | Test design studies. Selected examples inform the boundary controls without turning every experiment into a requirement. |
| X5 | 55 | Tree design, parameter and cost studies. A proposed optimization needs its own model and measurements. |
| X6 | 92 | Other implementations or integrations using this BIP as a comparator. The owning code lies outside this fork. |

An initial cut at 01:44:17 UTC contained 2,468 entries, 401 direct findings and 283 accepted direct findings. [FND-046299](https://shrincs.review/findings/FND-046299/), [FND-046713](https://shrincs.review/findings/FND-046713/) and [FND-047646](https://shrincs.review/findings/FND-047646/) explain the three additional accepted records, all X6. [FND-047663](https://shrincs.review/findings/FND-047663/) and [FND-047844](https://shrincs.review/findings/FND-047844/) are additional direct records still awaiting a decision at the final cut. No primary assignment changed.

## Matching source lines

R0 staging pins refer to `5a6878a`, R1 and R2 to `4a01ad5`, and R3 and R4 to `aba7b30`. The packaged pins in use refer to `7bfbd44`. The R4 pin named `bip` is for the package. The pin named `bip-src` is for the staging source. Map `bip-XXXX.md` to `SHRINCS.md` and remove the `bip-XXXX/` directory prefix for auxiliary files. The reviewed fork's source lines take precedence.

1. Compare each source blob with its pin identity, using the fork's history and the saved package comparison. For the generated CSV use its SHA-256 fingerprint. The [lineage check](../checks/lineage.md) demonstrates why the historical signature CSV differs.
2. Use one-based inclusive line ranges and retain line endings. Use matching blocks from Python's `difflib.SequenceMatcher` with `autojunk=False`. Carry over a range only if the entire excerpt lies in one matching block and the byte slices agree. Repeated text still warrants checking the enclosing symbol.
3. Across the full table, 74 citations point to identical files, 1,603 matched passages in changed files, 558 need a fresh reading, three name whole files and one cites a generated CSV. A blank unchanged range is intentional. Do not use an approximate line offset as evidence.
4. For the 94 primary findings, 297 of 386 locations matched exactly. All 87 changed locations and both file-only references have [specific alternatives and qualifications](../drift.md). The other groups retain their original citations for inspection.

## Context beyond the index

The 66,249-node archive includes 7,350 reviews and 462 coverage notes. Of 28,934 recorded prior checks, 10,971 cited a BIP pin. The separate archive includes another 338 derived closures. The 46,301-entry task export has 9,094 matches to the pins and targets, including 5,565 with a stale baseline and 245 open at the cut. The 885 topics contained 3,191 distinct follow-up IDs. All were matched through MCP `list_follow_ups`, of which 870 named a related pin or target. These overlapping counts measure discovery work. They are not additional confirmed reports or an independent proof. No programs from finding attachments were run.

## Check the tables offline

Run from the report branch root in a checkout with the original file bytes. The first command checks the saved joins, review links, SHA-256 values of the source files, question assignments and range counts. The second also compares all proposed line ranges with Git diffs. It requires the 15 proposal commits to be present locally and was tested with Git 2.50.1. The checker does not fetch objects, contact a service or modify the checkout.

```sh
python3.13 -B -I -S review/data/verify.py
python3.13 -B -I -S review/data/verify.py --diffs
```

The checker tests internal consistency. The [source links](screening.tsv) are where to assess individual claims, and [validation notes](../validation.md) describe the experiments in this fork.
