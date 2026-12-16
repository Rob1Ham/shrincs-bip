# Decisions for all 46 questions

[Report](README.md) · [Inline sources](changes.md) · [Evidence index](evidence.md) · [Source comparison](drift.md)

**The entries are recommendations from this AI-assisted fork review.** No maintainer decision is implied. The 16 drafts cover 16 questions with 27 primary records. Five issues group 11 questions with 25 primary records. The remaining 19 questions, covering 43 primary records, have a reason to retain the current text, a test example, a dependency or a specific condition for reconsideration. The counts assign each record to one question even where a proposal addresses only part of that question.

[Wallet state](#wallet-state) · [Keys and recovery](#keys-and-recovery) · [Security claims](#security-claims) · [Explanations and figures](#explanations-and-figures) · [Tests](#tests) · [Vectors](#vectors) · [Python contracts](#python-contracts) · [Contributor tools](#contributor-tools)

## Why these groups

1. **Separate changes a reviewer can accept independently.** The storage examples in S1 share an arithmetic rule. T1 tests an interface. Neither depends on a decision about storage architecture.
2. **Decide the premise before changing advice.** S3 determines which replica assumptions matter for S4 and S5. K3 governs the key variants in K4 and K5, and K6 depends on retaining the pruning advice. F1 and F2 concern different paths and have separate issues.
3. **Separate examples from requirements.** V2 checks bytes and V3 identifies one key. V1 asks what the full suite should establish. V4 and V5 provide candidate positives, and V6 asks which rejection rules need portable controls. A reproducible file can still be insufficient.
4. **Preserve prior work.** PR 171 credited [FND-000020](https://shrincs.review/findings/FND-000020/). The [merge in this fork’s history](https://github.com/Rob1Ham/shrincs-bip/commit/70c9cf08a3e183a4e572e2f13f7ae9345261c9be) and [current warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3391-L3408) explain why F3 has no repeat patch. E1 and E2 retain the earlier overlap flag. This review makes no claim about the current state of work outside this fork.

Each question link opens its base lines and scope. The finding links below are the primary reports. For qualifying votes, objections and duplicates, use the [evidence index](evidence.md) and the linked review questions.

## Wallet state

[Restart, key and fault examples](choices.md)

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [S1](state-and-keys.md#s1) | [Draft 2](https://github.com/Rob1Ham/shrincs-bip/pull/2) · [Notes](changes.md#s1) | One storage rule covers all three examples. Retain the packing edit only if the byte budget needs an explicit assumption. | [FND-005913](https://shrincs.review/findings/FND-005913/) · [FND-027864](https://shrincs.review/findings/FND-027864/) |
| [S2](state-and-keys.md#s2) | [Draft 4](https://github.com/Rob1Ham/shrincs-bip/pull/4) · [Notes](changes.md#s2) | Define the next slot, serialize requests and distinguish failed writes from interrupted reservations. This leaves the persistence rules intact. | [FND-034277](https://shrincs.review/findings/FND-034277/) |
| [S3](state-and-keys.md#s3) | [Issue 17](https://github.com/Rob1Ham/shrincs-bip/issues/17) | Identify the trusted record on restart. Require an answer for a partial write, conflicting replicas, exhaustion and loss of the device. | [FND-000010](https://shrincs.review/findings/FND-000010/) · [FND-005956](https://shrincs.review/findings/FND-005956/) |
| [S4](state-and-keys.md#s4) | [Issue 17](https://github.com/Rob1Ham/shrincs-bip/issues/17) · depends | First decide S3. Then identify the trusted key position, directions and path length in the [offloading example](choices.md#restart-decisions). Leave the wire format open. | [FND-005942](https://shrincs.review/findings/FND-005942/) |
| [S5](state-and-keys.md#s5) | [Issue 17](https://github.com/Rob1Ham/shrincs-bip/issues/17) · depends | Ask whether the compression example handles untrusted remote records. If it only handles trusted local data, no new decoding rule is needed here. | [FND-027799](https://shrincs.review/findings/FND-027799/) |
| [S6](state-and-keys.md#s6) | Keep qualification | Keep the condition about no further deposits. Count each new stateful signing round even when only the final transaction is broadcast. See [transaction revisions](choices.md#restart-decisions). | [FND-003257](https://shrincs.review/findings/FND-003257/) · [FND-013443](https://shrincs.review/findings/FND-013443/) |

## Keys and recovery

[Restart, key and fault examples](choices.md)

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [K1](state-and-keys.md#k1) | [Draft 5](https://github.com/Rob1Ham/shrincs-bip/pull/5) · [Notes](changes.md#k1) | Narrow the change to reproducing the key pair from the seed and original structure. [Shared budgets and seed independence](choices.md#key-recovery-and-import-decisions) are separate policy questions. | [FND-000004](https://shrincs.review/findings/FND-000004/) · [FND-000018](https://shrincs.review/findings/FND-000018/) · [FND-028562](https://shrincs.review/findings/FND-028562/) |
| [K2](state-and-keys.md#k2) | Keep in context | Keep the parameter qualification in the surrounding text. Qualify both key prefixes if the figure must stand alone. Key secrecy and cross-protocol use are separate issues. | [FND-003993](https://shrincs.review/findings/FND-003993/) · [FND-004209](https://shrincs.review/findings/FND-004209/) · [FND-031484](https://shrincs.review/findings/FND-031484/) |
| [K3](state-and-keys.md#k3) | [Issue 18](https://github.com/Rob1Ham/shrincs-bip/issues/18) | Decide whether stateless-only use means choosing a path with a standard key or defining another key form. Preserve the equality check on import. | [FND-000256](https://shrincs.review/findings/FND-000256/) · [FND-000407](https://shrincs.review/findings/FND-000407/) |
| [K4](state-and-keys.md#k4) | [Issue 18](https://github.com/Rob1Ham/shrincs-bip/issues/18) · depends | Keep the two supported shapes. A custom shape needs a reproducible leaf order and identifier before another device can import it. | [FND-000561](https://shrincs.review/findings/FND-000561/) · [FND-003329](https://shrincs.review/findings/FND-003329/) |
| [K5](state-and-keys.md#k5) | [Issue 18](https://github.com/Rob1Ham/shrincs-bip/issues/18) · depends | Treat pruning as research until the same strategy and key can be recovered on a replacement device. Assess privacy separately. | [FND-000132](https://shrincs.review/findings/FND-000132/) · [FND-026570](https://shrincs.review/findings/FND-026570/) |
| [K6](state-and-keys.md#k6) | [Issue 18](https://github.com/Rob1Ham/shrincs-bip/issues/18) · depends | Revisit an alternative randomizer only if K5 retains a need for it. Preserve the specified inputs, keying and output lengths. | [FND-000825](https://shrincs.review/findings/FND-000825/) · [FND-028775](https://shrincs.review/findings/FND-028775/) |
| [K7](state-and-keys.md#k7) | Protocol decision | Registration requirements belong to the consuming protocol. A single signature does not establish control of both paths. Keep verification unchanged. | [FND-028537](https://shrincs.review/findings/FND-028537/) |

## Security claims

[Restart, key and fault examples](choices.md)

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [F1](claims-and-wording.md#f1) | [Issue 19](https://github.com/Rob1Ham/shrincs-bip/issues/19) | Separate evidence of the reservation from evidence about the released result. A committed position stays spent if a release check fails. | [FND-000505](https://shrincs.review/findings/FND-000505/) · [FND-000841](https://shrincs.review/findings/FND-000841/) · [FND-002809](https://shrincs.review/findings/FND-002809/) · [FND-004383](https://shrincs.review/findings/FND-004383/) · [FND-028940](https://shrincs.review/findings/FND-028940/) |
| [F2](claims-and-wording.md#f2) | [Issue 20](https://github.com/Rob1Ham/shrincs-bip/issues/20) | Require an explicit signer design before interpreting the intermediate-root examples. Keep the warning about final verification and extra randomness. | [FND-000842](https://shrincs.review/findings/FND-000842/) · [FND-001258](https://shrincs.review/findings/FND-001258/) · [FND-001619](https://shrincs.review/findings/FND-001619/) · [FND-028698](https://shrincs.review/findings/FND-028698/) · [FND-029865](https://shrincs.review/findings/FND-029865/) |
| [F3](claims-and-wording.md#f3) | Already covered | Preserve the existing warning from PR 171. Clarify the voting analogy only if readers mistake signer-chosen encodings for two fixed byte strings. Keep the stateless qualification separate. | [FND-002215](https://shrincs.review/findings/FND-002215/) |
| [F4](claims-and-wording.md#f4) | Keep scope | Keep the current authorization claim scoped to `txid`. A broader claim about `wtxid` or a different consuming protocol needs its own argument. | [FND-027800](https://shrincs.review/findings/FND-027800/) |
| [F5](claims-and-wording.md#f5) | Keep qualifications | Keep the target distinct from proof assumptions and numerical bounds. Revisit if a result uses the same parameters and model as the claim. | [FND-000014](https://shrincs.review/findings/FND-000014/) |

## Explanations and figures

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [E1](claims-and-wording.md#e1) | Hold | Hold for the recorded overlap. The recovered 16-byte FORS key goes directly to the hypertree. If a wording gap remains, change the source docstring and regenerate the specification together. | [FND-017455](https://shrincs.review/findings/FND-017455/) |
| [E2](claims-and-wording.md#e2) | Hold | Review the rendered FORS and hypertree figures with their captions after E1. Distinguish the forest compression, layer-zero message and per-tree height before considering artwork changes. | [FND-031462](https://shrincs.review/findings/FND-031462/) · [FND-033447](https://shrincs.review/findings/FND-033447/) |
| [E3](claims-and-wording.md#e3) | [Draft 9](https://github.com/Rob1Ham/shrincs-bip/pull/9) · [Notes](changes.md#e3) | Name depth zero in the error description. The validation and returned error already agree with the specification. | [FND-000457](https://shrincs.review/findings/FND-000457/) |
| [E4](claims-and-wording.md#e4) | [Draft 10](https://github.com/Rob1Ham/shrincs-bip/pull/10) · [Notes](changes.md#e4) | Use one unrounded throughput rate and a supported balanced tree. State the assumed signing rate and distinguish it from a measured benchmark. | [FND-000224](https://shrincs.review/findings/FND-000224/) · [FND-002461](https://shrincs.review/findings/FND-002461/) |
| [E5](claims-and-wording.md#e5) | [Draft 11](https://github.com/Rob1Ham/shrincs-bip/pull/11) · [Notes](changes.md#e5) | Name the depth for the signing average, qualify the verification range for a fixed key and correct a comment. Keep numerical parameters fixed. | [FND-000221](https://shrincs.review/findings/FND-000221/) · [FND-000231](https://shrincs.review/findings/FND-000231/) · [FND-015662](https://shrincs.review/findings/FND-015662/) |
| [E6](claims-and-wording.md#e6) | Needs comparator | Request a named comparator, inclusion of public keys and a matching signature budget before endorsing a new size estimate. Avoid substituting another unsupported percentage. | [FND-000126](https://shrincs.review/findings/FND-000126/) · [FND-026163](https://shrincs.review/findings/FND-026163/) |
| [E7](claims-and-wording.md#e7) | Keep warning | The draft already warns about impractical depths. A valid call can exceed a resource budget without returning a new algorithm error. | [FND-029756](https://shrincs.review/findings/FND-029756/) |
| [E8](claims-and-wording.md#e8) | No broad edit | Avoid a global change in keyword casing. Reopen only for a particular instruction whose obligation is genuinely ambiguous. | [FND-000116](https://shrincs.review/findings/FND-000116/) |
| [E9](claims-and-wording.md#e9) | Editor decision | Keep version policy with the editors. A storage-only change is a useful test case. Date historical parameters only with contemporary evidence. | [FND-028323](https://shrincs.review/findings/FND-028323/) · [FND-028328](https://shrincs.review/findings/FND-028328/) · [FND-028331](https://shrincs.review/findings/FND-028331/) · [FND-028805](https://shrincs.review/findings/FND-028805/) · [FND-028856](https://shrincs.review/findings/FND-028856/) |

## Tests

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [T1](tests-and-tools.md#t1) | [Draft 3](https://github.com/Rob1Ham/shrincs-bip/pull/3) · [Notes](changes.md#t1) | Check key and context lengths on both paths from matching positive controls. A changed context can also explain rejection. | [FND-005935](https://shrincs.review/findings/FND-005935/) · [FND-015832](https://shrincs.review/findings/FND-015832/) |
| [T2](tests-and-tools.md#t2) | [Draft 6](https://github.com/Rob1Ham/shrincs-bip/pull/6) · [Notes](changes.md#t2) | Use fixed WOTS-TW digits and WOTS+C sums of 239, 240 and 241. The [independent arithmetic](checks/README.md) avoids testing a helper against itself. | [FND-014768](https://shrincs.review/findings/FND-014768/) |
| [T3](tests-and-tools.md#t3) | [Draft 7](https://github.com/Rob1Ham/shrincs-bip/pull/7) · [Notes](changes.md#t3) | Check the signature digest and public key using the [separate construction](checks/README.md). These are two checks on one worked example. | [FND-015244](https://shrincs.review/findings/FND-015244/) |
| [T4](tests-and-tools.md#t4) | [Draft 8](https://github.com/Rob1Ham/shrincs-bip/pull/8) · [Notes](changes.md#t4) | Test the current 32-bit balanced-depth limit with the expensive root computation isolated. No construction of a full depth-32 tree is implied. | [FND-027005](https://shrincs.review/findings/FND-027005/) |

## Vectors

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [V1](tests-and-tools.md#v1) | [Issue 21](https://github.com/Rob1Ham/shrincs-bip/issues/21) | Choose what counts as complete. Review the [47-function inventory](coverage.md) and [worked calls](examples/README.md) before adopting shared fixtures. | [FND-029674](https://shrincs.review/findings/FND-029674/) |
| [V2](tests-and-tools.md#v2) | [Draft 15](https://github.com/Rob1Ham/shrincs-bip/pull/15) · [Notes](changes.md#v2) | Compare fresh bytes in a temporary directory. Default builds stop writing CSVs and their fingerprints. An explicit refresh remains available. | [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/) |
| [V3](tests-and-tools.md#v3) | [Draft 16](https://github.com/Rob1Ham/shrincs-bip/pull/16) · [Notes](changes.md#v3) | Append one reproducible key row for three signing examples. Only the key CSV fingerprint changes. [Existing table history](checks/lineage.md) is independent of that proposal. | [FND-002517](https://shrincs.review/findings/FND-002517/) |
| [V4](tests-and-tools.md#v4) | Worked examples | Keep the [boundary signatures](vectors/README.md#v4) and [independent root checks](vectors/roots.md) on the report branch pending V1. Four-byte middle positions remain untested by this addition. | [FND-001349](https://shrincs.review/findings/FND-001349/) · [FND-001971](https://shrincs.review/findings/FND-001971/) · [FND-002164](https://shrincs.review/findings/FND-002164/) · [FND-004473](https://shrincs.review/findings/FND-004473/) · [FND-028430](https://shrincs.review/findings/FND-028430/) |
| [V5](tests-and-tools.md#v5) | Worked examples | Keep [stateless inputs and hash controls](vectors/README.md#v5) separate from the shared suite. The [five-layer check](vectors/roots.md) does not establish exhaustive checksum coverage. | [FND-000154](https://shrincs.review/findings/FND-000154/) · [FND-002790](https://shrincs.review/findings/FND-002790/) · [FND-004647](https://shrincs.review/findings/FND-004647/) · [FND-006014](https://shrincs.review/findings/FND-006014/) · [FND-031212](https://shrincs.review/findings/FND-031212/) |
| [V6](tests-and-tools.md#v6) | [Issue 21](https://github.com/Rob1Ham/shrincs-bip/issues/21) · depends | Use [two positive controls and 12 length rejections](vectors/controls.md) as examples. Decide the rejection format and key provenance separately. Isolating the leaf-index rule remains open. | [FND-028897](https://shrincs.review/findings/FND-028897/) · [FND-033541](https://shrincs.review/findings/FND-033541/) |

## Python contracts

[Observed inputs and outputs](contracts.md)

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [P1](tests-and-tools.md#p1) | Keep contract | Keep the internal node helper’s stated input domain. The public operations already reject a supported tree shape with depth zero. | [FND-018834](https://shrincs.review/findings/FND-018834/) |
| [P2](tests-and-tools.md#p2) | Keep contract | Preserve caller responsibilities and the explicit checks on verifier candidates. Optional Python diagnostics can live at the caller boundary. | [FND-002294](https://shrincs.review/findings/FND-002294/) · [FND-006507](https://shrincs.review/findings/FND-006507/) · [FND-012992](https://shrincs.review/findings/FND-012992/) |
| [P3](tests-and-tools.md#p3) | Needs measurement | Defer an earlier length check until measured savings and equivalent behavior are demonstrated. The current code rejects both tested wrong lengths. | [FND-025983](https://shrincs.review/findings/FND-025983/) |
| [P4](tests-and-tools.md#p4) | Keep order | The specified layer order is reproducible. Use the [five-layer trace](checks/lineage.md) as compatibility evidence. Keep fault guidance separate. | [FND-030083](https://shrincs.review/findings/FND-030083/) |

## Contributor tools

| Question | Route | Recommendation and limit | Primary evidence |
| --- | --- | --- | --- |
| [B1](tests-and-tools.md#b1) | [Draft 12](https://github.com/Rob1Ham/shrincs-bip/pull/12) · [Notes](changes.md#b1) | Document Python requirements by task, worktree hook discovery and packaging side effects. The build commands stay the same. | [FND-019372](https://shrincs.review/findings/FND-019372/) · [FND-019831](https://shrincs.review/findings/FND-019831/) · [FND-020594](https://shrincs.review/findings/FND-020594/) · [FND-034204](https://shrincs.review/findings/FND-034204/) |
| [B2](tests-and-tools.md#b2) | [Draft 13](https://github.com/Rob1Ham/shrincs-bip/pull/13) · [Notes](changes.md#b2) | A bounded parser change handles spaced values and malformed marker pairs. The affected cases use synthetic documents. The existing package was reproducible. | [FND-006137](https://shrincs.review/findings/FND-006137/) |
| [B3](tests-and-tools.md#b3) | [Draft 14](https://github.com/Rob1Ham/shrincs-bip/pull/14) · [Notes](changes.md#b3) | Preserve code examples, handle selected link forms and defer file access until command execution. This helper covers a documented subset of Markdown. | [FND-006104](https://shrincs.review/findings/FND-006104/) |
| [B4](tests-and-tools.md#b4) | Research only | The [calculator checks](contracts.md) identify experimental edge cases and a framing difference. Published comparisons keep the same rounded values. | [FND-007109](https://shrincs.review/findings/FND-007109/) · [FND-007208](https://shrincs.review/findings/FND-007208/) · [FND-007941](https://shrincs.review/findings/FND-007941/) · [FND-015217](https://shrincs.review/findings/FND-015217/) · [FND-023475](https://shrincs.review/findings/FND-023475/) · [FND-024966](https://shrincs.review/findings/FND-024966/) |

## Record a decision

Use the [fork discussion](https://github.com/Rob1Ham/shrincs-bip/discussions/1) for general feedback. For a specific edit, use its inline note. For an assumption, use the corresponding issue. A useful response names the question, the disposition, a reason and the source line or test that changed the decision. For a partial acceptance, identify the part to keep and leave the rest open. Silence records no decision.
| [B5](tests-and-tools.md#b5) | [Draft 22](https://github.com/Rob1Ham/shrincs-bip/pull/22) · [Notes](changes.md#b5) | Refuse a Python layout if removing whole lines would discard code. Current DOC blocks are unaffected. Review independently of marker parsing. | [FND-053029](https://shrincs.review/findings/FND-053029/) |
