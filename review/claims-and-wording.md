# Security claims and wording

[Overview](README.md) · [Decisions](decisions.md) · [Cited changes](changes.md) · [Evidence](evidence.md)

Review the two signing paths independently. The fault guidance in F1 and F2 needs a stated fault model. The remaining questions concern what readers can infer from the examples, tables and version history.

## F1

**What protection does a durable state update provide during signing?**

Read the [stateful fault comparison](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3389) beside the [persistence rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3019). Ask whether the comparison assumes that the reserved counter and selected leaf stay consistent throughout signing. [FND-000505](https://shrincs.review/findings/FND-000505/) and [FND-004383](https://shrincs.review/findings/FND-004383/) cover different points in that process. [FND-031306](https://shrincs.review/findings/FND-031306/) duplicates the first concern.

Check the [signer and verifier rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1652-L1656) separately. Treat [FND-002809](https://shrincs.review/findings/FND-002809/) and [FND-000841](https://shrincs.review/findings/FND-000841/) as one question about checking the computation, given the narrower reading in [REV-004534](https://shrincs.review/findings/FND-000841/#REV-004534) and the duplicate vote in [REV-004535](https://shrincs.review/findings/FND-000841/#REV-004535). Keep retries with S2, using [FND-028940](https://shrincs.review/findings/FND-028940/) as qualified by [REV-005651](https://shrincs.review/findings/FND-028940/#REV-005651) and [REV-005665](https://shrincs.review/findings/FND-028940/#REV-005665). Retain a likelihood comparison only if the assumptions behind it are clear.

## F2

**Which computations do the stateless fault checks cover?**

Compare the [two suggested checks](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3387) against the FORS output and each hypertree layer. For [FND-000842](https://shrincs.review/findings/FND-000842/), separate coverage from the cost of caching, accounting for [REV-004539](https://shrincs.review/findings/FND-000842/#REV-004539) and [REV-004540](https://shrincs.review/findings/FND-000842/#REV-004540). Compare the signer architectures in [FND-001258](https://shrincs.review/findings/FND-001258/) and [FND-001619](https://shrincs.review/findings/FND-001619/). [FND-001472](https://shrincs.review/findings/FND-001472/) duplicates the first.

Preserve the warning about final verification. Ask where repeated computations can agree despite a fault ([FND-029865](https://shrincs.review/findings/FND-029865/)) and what additional randomness changes ([FND-028698](https://shrincs.review/findings/FND-028698/), [REV-004741](https://shrincs.review/findings/FND-028698/#REV-004741)). Keep examples conditional on the design and available resources. [FND-034017](https://shrincs.review/findings/FND-034017/) concerns other implementations and cannot establish a gap here on its own.

## F3

**Who chooses the two messages in the voting example?**

PR 171 already credited [FND-000020](https://shrincs.review/findings/FND-000020/) and covered the [message-binding warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L181-L187). Preserve that warning. Check whether readers of the [voting example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3396-L3408) understand A and B as alternatives whose encodings the signer can choose. If they read them as two predetermined byte strings, clarify that assumption alone. [FND-002215](https://shrincs.review/findings/FND-002215/) and [REV-000868](https://shrincs.review/findings/FND-002215/#REV-000868) refine the stateless analysis separately.

## F4

**Which transaction identifier does the hybrid argument cover?**

The [hybrid rationale](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L252-L267) discusses authorization and the transaction identifier (`txid`). Ask whether a reader could extend that argument to the witness transaction identifier (`wtxid`). Limit any clarification to this distinction, following [FND-027800](https://shrincs.review/findings/FND-027800/) and the narrower readings in [REV-005558](https://shrincs.review/findings/FND-027800/#REV-005558), [REV-005559](https://shrincs.review/findings/FND-027800/#REV-005559) and [REV-005560](https://shrincs.review/findings/FND-027800/#REV-005560). [FND-031566](https://shrincs.review/findings/FND-031566/) is a duplicate. [FND-020105](https://shrincs.review/findings/FND-020105/) remains under review, so leave broader hybrid claims open.

## F5

**Can readers distinguish the security target from the proof?**

Read the [abstract](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L23-L25), [security claim](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L181-L185) and [category rationale](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L275-L280) together. [FND-000014](https://shrincs.review/findings/FND-000014/) concerns an earlier baseline. Check the scope qualifications in [REV-000301](https://shrincs.review/findings/FND-000014/#REV-000301), [REV-000361](https://shrincs.review/findings/FND-000014/#REV-000361) and [REV-000735](https://shrincs.review/findings/FND-000014/#REV-000735). If the wording already separates the design target, proof assumptions and numerical bounds, close here. Keep [FND-000422](https://shrincs.review/findings/FND-000422/), [FND-022787](https://shrincs.review/findings/FND-022787/) and [FND-045919](https://shrincs.review/findings/FND-045919/) with the analysis until their models and parameters match the specific claim under review.

## E1

**Does the FORS function return the public key itself?**

Hold for overlapping wording work. Trace the [16-byte result](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1550-L1552) into the [hypertree call](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1634-L1638). [FND-017455](https://shrincs.review/findings/FND-017455/) concerns whether the [docstring](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1521-L1522) and its [generated copy](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2737-L2738) imply an extra hash. Close if both describe the same value passing directly to layer zero.

## E2

**Can each diagram stand on its own?**

Hold until the overlapping caption and E1 wording settle. Compare the [FORS figure](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/fors.svg#L19) with the [root calculation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1546-L1552). Can readers distinguish `T_k` over the roots from `H` within a tree? See [FND-031462](https://shrincs.review/findings/FND-031462/).

In the [hypertree figure](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/hypertree.svg#L96-L124), follow the FORS key to the selected leaf in layer zero. Compare the [height label](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/hypertree.svg#L22) with [per-tree height](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L444) and [total height](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L485). Read [FND-033447](https://shrincs.review/findings/FND-033447/) with [REV-006493](https://shrincs.review/findings/FND-033447/#REV-006493) and [REV-006596](https://shrincs.review/findings/FND-033447/#REV-006596). Close any point the rendered figure and its caption already explain clearly.

## E3

**Does the error description include depth zero?**

Compare the [error class](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L241-L242) with [key generation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1713-L1718), [signing](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1842-L1848) and the [list of signing errors](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3369-L3370). [FND-000457](https://shrincs.review/findings/FND-000457/) calls for naming depth zero alongside unknown shapes and excessive balanced depths. Limit any correction to the description. Leave return values and entry conditions alone.

## E4

**How many usable slots does one minute of work buy?**

Recalculate the [throughput example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L370-L380) from one unrounded rate before converting to minutes, hours and days at five signatures per second ([FND-002461](https://shrincs.review/findings/FND-002461/)). Distinguish the number of leaves generated from a supported tree size ([FND-000224](https://shrincs.review/findings/FND-000224/)). With a limit of 115 million leaves, the largest single balanced tree has depth 26. Its 67,108,864 slots last about 155 days at that rate. Treat [FND-000268](https://shrincs.review/findings/FND-000268/) as a separate question about caching assumptions.

## E5

**Which costs are averages and which are bounds?**

Label the [hardware estimate](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L408-L409) as a UXMSS depth-255 signing average ([FND-000221](https://shrincs.review/findings/FND-000221/)). Check whether the [verification table](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L109-L118) implies that every fixed key reaches both endpoints ([FND-000231](https://shrincs.review/findings/FND-000231/)). The [ratio comment](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/__init__.py#L74-L75) should describe verification costs ([FND-015662](https://shrincs.review/findings/FND-015662/)). Keep the values unless a calculation under the same assumptions warrants a numerical change.

## E6

**What does each size comparison measure?**

For the [motivation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L38-L42), name the comparator and distinguish signatures alone from signatures plus public keys ([FND-000126](https://shrincs.review/findings/FND-000126/)). Separately, ask whether the [15% estimate](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L244-L250) follows from comparable parameters at the stated signature budget. [FND-026163](https://shrincs.review/findings/FND-026163/) and [REV-004265](https://shrincs.review/findings/FND-026163/#REV-004265) concern that estimate. Retain a numerical comparison only if another reader can reconstruct it.

## E7

**Does signing fallibility need a depth reminder?**

The [depth warning](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1818-L1823) already discusses computation cost. Read the [fallibility guidance](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3374-L3378) alongside it. Weigh [FND-029756](https://shrincs.review/findings/FND-029756/) against the objection in [REV-005747](https://shrincs.review/findings/FND-029756/#REV-005747) and the narrower readings in [REV-005787](https://shrincs.review/findings/FND-029756/#REV-005787), [REV-006561](https://shrincs.review/findings/FND-029756/#REV-006561) and [REV-006577](https://shrincs.review/findings/FND-029756/#REV-006577). Close if readers can distinguish a function returning an error from a valid call exceeding their resource budget.

## E8

**Does capitalization change a signer's obligations?**

Compare the [state rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3023) with the [type and assertion conventions](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L508-L544). For [FND-000116](https://shrincs.review/findings/FND-000116/), classify each instruction as a requirement, recommendation or example before considering a convention for keywords. If the obligation is clear in context, leave the wording alone. Any change to what a signer must do needs a separate decision.

## E9

**What makes two versions compatible?**

Use the [version rules and entries](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3432-L3443) to classify a change that preserves algorithm inputs and outputs while altering stored signing state. Read [FND-028323](https://shrincs.review/findings/FND-028323/) alongside the objection in [REV-004759](https://shrincs.review/findings/FND-028323/#REV-004759). Determine when the development exception ends ([FND-028328](https://shrincs.review/findings/FND-028328/)), whether entries flag security changes ([FND-028331](https://shrincs.review/findings/FND-028331/)) and who records them ([FND-028805](https://shrincs.review/findings/FND-028805/), [REV-004770](https://shrincs.review/findings/FND-028805/#REV-004770)).

Treat the earliest parameter history separately ([FND-028856](https://shrincs.review/findings/FND-028856/), [REV-005617](https://shrincs.review/findings/FND-028856/#REV-005617)). Leave historical entries intact unless a dated source identifies the parameters for that version.
