# BIP 363 review questions

**Start with [S1, the storage examples](pilots.md#s1).** Imagine restarting a wallet after its fourth and final reservation. How does it distinguish the exhausted key from one with a slot left? The [guide](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L186-L187) budgets two bits for four slots. A self-contained field needs five states. A wallet that records exhaustion separately can still use two bits for the next position.

This is an independent, AI-assisted review of [the fork at `c0cccc6`](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439). The questions below invite technical review. They imply no change to the draft, endorsement by its authors or independent verification of every report.

## Pick a question

| If you have time to review… | Start here | What would settle it? |
| --- | --- | --- |
| One documentation correction | [S1 · storage arithmetic](pilots.md#s1) | Check the one-byte claim, the packing assumption and the four-slot example under the same counting rule. |
| One independent test proposal | [T1 · public key and context boundaries](pilots.md#t1) | Point to equivalent tests with passing controls on both paths, or identify which controls are missing. |
| Wallet state | [S2 · interruptions](state-and-keys.md#s2) and [S3 · replicas](state-and-keys.md#s3) | Distinguish a failed durable write from a crash after reservation. Decide which copies establish current state before discussing offloading. |
| Recovery | [K1 · seed, shape and depth](state-and-keys.md#k1) | Identify what is needed to recover the same key and which uses share a signing budget. |
| Security claims | [F1 · stateful](claims-and-wording.md#f1) and [F2 · stateless](claims-and-wording.md#f2) | Review the assumptions separately. A clarification of one path need not change the other. |
| Existing work | [F3 · security claims](claims-and-wording.md#f3) and [E1–E2 · FORS explanation](claims-and-wording.md#e1) | Preserve the merged clarification. Check for a remaining gap in the figures before suggesting any further edits. |

One useful response gives the **question ID**, a **disposition** (change, narrow, already covered, defer or leave unchanged), and **one reason** with a source line or test if available. For example, “S1 · narrow to the two sizing sentences. The packing example already treats the rate as an assumption.” Each question can stand on its own.

## Browse all 45 questions

| Area | Questions | Primary records |
| --- | ---: | ---: |
| [State and storage](state-and-keys.md#s1) · [Keys and recovery](state-and-keys.md#k1) | 13 | 24 |
| [Security claims](claims-and-wording.md#f1) · [Explanations and figures](claims-and-wording.md#e1) | 14 | 31 |
| [Tests](tests-and-tools.md#t1) · [Vectors](tests-and-tools.md#v1) · [Python contracts](tests-and-tools.md#p1) · [Contributor tools](tests-and-tools.md#b1) | 18 | 39 |

The [evidence index](evidence.md) links each of the 94 primary records to one question, its review edition, severity and qualifying reviews. The [two pilot briefs](pilots.md) show how to carry the evidence into individual changes. Other references provide context, objections or prior work. A question can close without a patch.

## How the evidence was selected

The [public index](https://shrincs.review/data/content/d8b483b5af38fd4f70a05cded08d37e91346994fc21da6f02b445e250a980e3f.json) at **2026-12-16 01:44:17 UTC** contained 2,468 entries. Of those, 401 cited the staging or packaged BIP source directly. The site classified 283 as accepted. A search across other topics and linked records supplied additional context. The [MCP service](https://shrincs.review/results.txt) provided a second check on IDs, outcomes and related reviews. A later comparison found two additional accepted wallet reports, [FND-046299](https://shrincs.review/findings/FND-046299/) and [FND-046713](https://shrincs.review/findings/FND-046713/). Neither changed this selection.

Of the 283, the 94 selected here include 11 medium, 25 low and 58 informational records. The remaining 189 cover already addressed points (3), older limits (5), separate analyses (3), test studies (34), optimization studies (55) and other implementations (89). [FND-000020](https://shrincs.review/findings/FND-000020/) is an example of a covered finding. PR 171 credited it directly, and [the clarification is present in this fork](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3391-L3408).

The site's decisions can include automated review. Each report describes a particular edition. The linked lines in this fork take precedence when deciding whether the observation still applies. The [snapshot manifest](https://shrincs.review/data/content-manifest.json) and [finding records for this snapshot](https://shrincs.review/data/content/ebb1a08413e79ad6db0cc63986d0ee15afa9825166fea8aaac8d12f3e6085322.json) allow a fresh comparison. No implementation changes or test results are claimed here.
