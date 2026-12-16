# BIP 363 independent review

[46 decisions](decisions.md) · [16 drafts and 65 inline notes](changes.md) · [Evidence by question](evidence.md) · [Test results](validation.md) · [Fork discussion](https://github.com/Rob1Ham/shrincs-bip/discussions/1)

**What does a wallet remember after reserving its fourth and final signature?** The [current example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L186-L187) budgets two bits. Those bits already name all four next positions. Counting exhaustion in the same field gives five states and takes three bits. A separate exhaustion flag also works. Follow [FND-005913](https://shrincs.review/findings/FND-005913/) through [draft 2](https://github.com/Rob1Ham/shrincs-bip/pull/2) to the [specific edit and its review evidence](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273088).

This AI-assisted review compares [the fork at `c0cccc61`](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439) with the public SHRINCS Review records. Each proposal targets the same frozen `review-base` in this fork. All are unmerged. The report lives on `bip-363-review`, separately from the proposal branches. No maintainer decision or endorsement is implied.

**Latest addition.** [Draft 22](https://github.com/Rob1Ham/shrincs-bip/pull/22) addresses [FND-053029](https://shrincs.review/findings/FND-053029/). It stops a future edit from dropping a signature or statement from the generated document. [What changed since the first report](refresh.md) separates the bulk export from newer live MCP records.

## Choose a starting point

| To review | Open | Main question |
| --- | --- | --- |
| One wording change or one test | [S1 and T1 briefs](pilots.md) · [Boundary tests](https://github.com/Rob1Ham/shrincs-bip/pull/3) | Can the example be made precise? Can the tests distinguish an invalid length from a valid input that already fails? |
| Wallet state and recovery | [13 questions](state-and-keys.md) · [Worked cases](choices.md) | When does a reservation count, and what can a recovered key establish about prior use? |
| Security claims and explanations | [14 questions](claims-and-wording.md) · [Arithmetic and expected values](checks/README.md) | Which claim follows from the stated assumptions, and which needs more evidence? |
| Tests, vectors and tools | [19 questions](tests-and-tools.md) · [Python contracts](contracts.md) | Which behaviors can be checked without changing a public interface or choosing a new requirement? |
| Vector coverage | [Coverage by function](coverage.md) · [47 replayable examples](examples/README.md) · [Supplemental cases](vectors/README.md) | What can another implementation reproduce? Which outcomes still need agreement? |

**Why 16 drafts?** Each has a specific change a reviewer can assess independently. Five issues group 11 questions that depend on a design choice. For the remaining 19, the [decision index](decisions.md) records why to keep the text, use an example, defer a change or revisit an earlier conclusion.

## Questions that need a decision

| Issue | Decision before proposing text |
| --- | --- |
| [17 · Replicas and offloading](https://github.com/Rob1Ham/shrincs-bip/issues/17) | Which state record establishes the next usable slot after an interruption? |
| [18 · Key import](https://github.com/Rob1Ham/shrincs-bip/issues/18) | Which variants should an importer accept and which checks apply to each? |
| [19 · Stateful faults](https://github.com/Rob1Ham/shrincs-bip/issues/19) | What should the guidance assume about a signer and a reserved position? |
| [20 · Stateless faults](https://github.com/Rob1Ham/shrincs-bip/issues/20) | Which fault assumptions and limits belong in the stateless discussion? |
| [21 · Conformance](https://github.com/Rob1Ham/shrincs-bip/issues/21) | Which algorithms, positive examples and rejection checks should count toward completion? |

A useful response names the question, the suggested disposition and one reason with a source line or test. Feedback can stay in the [fork discussion](https://github.com/Rob1Ham/shrincs-bip/discussions/1) or on the relevant proposal. One decision can stand on its own.

## How the evidence was selected

The **16 December 2026, 11:17:24 UTC** R4 snapshot contains 2,569 index entries. Of 412 findings citing the staging or packaged BIP directly, 289 were marked accepted. The [screening table](data/screening.tsv) accounts for every direct finding. The [method and snapshot hashes](data/README.md) describe the public exports, MCP checks, broader search, exclusions and limits.

The [95 primary findings](evidence.md) include 11 medium, 25 low and 59 informational reports. The evidence index highlights all 49 narrower, opposing or duplicate votes among 180 attached reviews. Thirty-four primary findings had no recorded vote. A site outcome describes a report about a particular edition. Check the linked lines in the fork before relying on it. For the 90 primary citations whose source had changed or lacked line numbers, see the [source comparison](drift.md).

Prior work matters. PR 171 credited [FND-000020](https://shrincs.review/findings/FND-000020/). Its [merge in this fork’s history](https://github.com/Rob1Ham/shrincs-bip/commit/70c9cf08a3e183a4e572e2f13f7ae9345261c9be) and [current warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3391-L3408) explain why [F3](claims-and-wording.md#f3) preserves the clarification.

## What was checked

All 16 revisions passed their individual test suites. Applying the proposals together in a disposable directory produced 77 passing tests. The [validation guide](validation.md) links the tested revisions, commands and independent checks. The [inline source table](data/changes.tsv) lets a reader verify the coverage of all 450 nonblank added lines. Test data are public and synthetic. These checks cannot establish production security or a complete conformance standard.
