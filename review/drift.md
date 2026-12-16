# Reading changed citations

[Report](README.md) · [Evidence](evidence.md) · [Full location table](data/locations.tsv)

A finding may cite a paragraph that moved, an older parameter or a whole file. This table covers every such citation in the 95 primary reports. Of 390 locations, 300 matched exactly. For the other 90, the middle column points to the passage that bears on the claim in the [reviewed fork](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439). It can be narrower than the old excerpt. The right column records the reason for using that passage or qualifying the claim.

The original file and line numbers refer to the source identified by the finding, including the packaged version where applicable. Follow the finding link for that edition. Every line reference in the middle column is to this fork before the proposed changes. See [how the comparison works](data/README.md#matching-source-lines).

## S1

[Review question](state-and-keys.md#s1) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-005913](https://shrincs.review/findings/FND-005913/) · `SHRINCS.md` · 2979–2994 | [SHRINCS.md · 3015–3017](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3017) | The counter now advances before computation. Recording exhaustion still requires a distinct state for the final reservation. |
| [FND-005913](https://shrincs.review/findings/FND-005913/) · `impl/shrincs.py` · 1774–1785 | [impl/shrincs.py · 1773–1783](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1773-L1783) | Only the balanced capacity check changed. The unbalanced tree still has one more slot than its depth, plus the exhausted state. |
| [FND-027864](https://shrincs.review/findings/FND-027864/) · `impl/shrincs.py` · 107–108 | [impl/shrincs.py · 107–108](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L107-L108) | Balanced depth and index width fell from 64 to 32. Even the lower limits allow more positions than a one-byte counter can hold. |

## S2

[Review question](state-and-keys.md#s2) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-034277](https://shrincs.review/findings/FND-034277/) · `docs/state.md` · 11–161 | [docs/state.md · 36–47](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L36-L47) | The guide now names every configured store. Request ordering remains implicit here even though the specification prohibits concurrent signing. |

## S3

[Review question](state-and-keys.md#s3) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000010](https://shrincs.review/findings/FND-000010/) · `SHRINCS.md` · 2884–2899 | [SHRINCS.md · 3012–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3023) | The rules now require persistence before signing and cover failed writes. Recovery still has to respect the ban on restoring counters. |
| [FND-000010](https://shrincs.review/findings/FND-000010/) · `docs/state.md` · 27–72 | [docs/state.md · 38–47](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L38-L47) | The guide now requires all configured stores to commit. This closes the exception for missing stores but leaves replica freshness open. |
| [FND-000010](https://shrincs.review/findings/FND-000010/) · `docs/state.md` · 149–175 | [docs/state.md · 153–175](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L153-L175) | Only the footnote label changed. Selecting the highest authentic counter still assumes a current copy survived. |
| [FND-005956](https://shrincs.review/findings/FND-005956/) · `SHRINCS.md` · 2995–3001 | [SHRINCS.md · 3019–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3019-L3023) | A failed write now requires an abort or stateless signing. Key binding and the order of replica updates remain unspecified. |

## S4

[Review question](state-and-keys.md#s4) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-005942](https://shrincs.review/findings/FND-005942/) · `SHRINCS.md` · 2974–3001 | [SHRINCS.md · 3015–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023) | The rules now address failed writes before signing. They still leave open how the device checks a host proof for the selected key. |

## S5

[Review question](state-and-keys.md#s5) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-027799](https://shrincs.review/findings/FND-027799/) · `SHRINCS.md` · 2995–3001 | [SHRINCS.md · 3019–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3019-L3023) | The new rule covers failed writes. It gives no instructions for authenticating compressed records or limiting decoded size. |
| [FND-027799](https://shrincs.review/findings/FND-027799/) · `docs/state.md` · 163–199 | [docs/state.md · 171–196](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L171-L196) | Only the intervening address example changed. Combining remote storage with compression still leaves decoding order and size limits open. |

## S6

[Review question](state-and-keys.md#s6) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-003257](https://shrincs.review/findings/FND-003257/) · `SHRINCS.md` · 2974–3001 | [SHRINCS.md · 3015–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023) | The update now precedes computation. Each new stateful signing round requires its own reservation, even before broadcast. |
| [FND-003257](https://shrincs.review/findings/FND-003257/) · `docs/state.md` · 177–186 | [docs/state.md · 181–184](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L181-L184) | The guide softened its claim about later receipts. It still omits signing successive revisions of a transaction before broadcast. |
| [FND-013443](https://shrincs.review/findings/FND-013443/) · `SHRINCS.md` · 2974–3000 | [SHRINCS.md · 3015–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023) | The counter update now precedes signing. Neither a confirmed spend nor an empty address creates an exception. |
| [FND-013443](https://shrincs.review/findings/FND-013443/) · `docs/state.md` · 177–187 | [docs/state.md · 181–184](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L181-L184) | The guide now qualifies the economic claim and limits it to a key that holds and receives no funds. Later deposits fall outside it. |

## K1

[Review question](state-and-keys.md#k1) · 3 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000004](https://shrincs.review/findings/FND-000004/) · `SHRINCS.md` · 182–193 | [SHRINCS.md · 194–196](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L194-L196) | Only the hash name gained a hyphen. The budget per public key still leaves counting across structures with a shared stateless key open. |
| [FND-000018](https://shrincs.review/findings/FND-000018/) · `SHRINCS.md` · 447–465 | [SHRINCS.md · 491–505](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L491-L505) | Only the hash name gained a hyphen. The seed split still describes one key and leaves per-address derivation open. |
| [FND-000018](https://shrincs.review/findings/FND-000018/) · `SHRINCS.md` · 1199–1200 | [SHRINCS.md · 1257](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1257) | The edit hyphenates the hash name. Caching work for one public seed gives no guidance on sharing that seed across keys. |
| [FND-000018](https://shrincs.review/findings/FND-000018/) · `docs/state.md` · 177–186 | [docs/state.md · 179–184](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L179-L184) | The economic claim is now qualified. The example still assumes a distinct key per address without giving a derivation rule. |

## K2

[Review question](state-and-keys.md#k2) · 3 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-003993](https://shrincs.review/findings/FND-003993/) · `SHRINCS.md` · 1023–1138 | [SHRINCS.md · 1147–1164](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1147-L1164) | The index narrowed to 32 bits. The deterministic randomizer definition alone cannot quantify the effects of disclosing its secret. |
| [FND-003993](https://shrincs.review/findings/FND-003993/) · `SHRINCS.md` · 1143–1222 | [SHRINCS.md · 1226–1239](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1226-L1239) | The 32-bit index still occupies eight bytes in the message hash. The narrower type leaves the encoding of supported positions intact. |
| [FND-003993](https://shrincs.review/findings/FND-003993/) · `impl/shrincs.py` · 515–606 | [impl/shrincs.py · 583–606](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L583-L606) | The randomizer now takes a 32-bit index. Its eight-byte encoding and reliance on a secret key are unchanged. |
| [FND-003993](https://shrincs.review/findings/FND-003993/) · `impl/shrincs.py` · 1744–1786 | [impl/shrincs.py · 1743–1759](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1743-L1759) | The selector now returns a 32-bit index for a 64-bit counter. It locates a leaf without using the secret randomizer key. |
| [FND-031484](https://shrincs.review/findings/FND-031484/) · `bip-XXXX.md` · 2942–2958 | [SHRINCS.md · 2972–2982](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2972-L2982) | Only the image path changed. The prose already identifies the nonstandard parameters, leaving a question about the standalone labels. |

## K3

[Review question](state-and-keys.md#k3) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000256](https://shrincs.review/findings/FND-000256/) · `SHRINCS.md` · 378–390 | [SHRINCS.md · 408–416](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L408-L416) | The nearby stateful cost changed units. The pruning advice still gives no import rule for a key with a different root. |
| [FND-000256](https://shrincs.review/findings/FND-000256/) · `SHRINCS.md` · 2277–2308 | [SHRINCS.md · 2307–2331](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2307-L2331) | The index limit now uses a named width and the separate leaf cap is gone. The design rules still give no custom generation procedure. |
| [FND-000407](https://shrincs.review/findings/FND-000407/) · `impl/shrincs.py` · whole file | [impl/shrincs.py · 1724–1729](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1724-L1729) | The report cited the whole file. The generator still computes the stateful root from the tree and offers no constant override. |

## K4

[Review question](state-and-keys.md#k4) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000561](https://shrincs.review/findings/FND-000561/) · `SHRINCS.md` · 2277–2319 | [SHRINCS.md · 2307–2336](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2307-L2336) | The text now uses one index limit throughout. Permission to design a custom shape still leaves generation and import open. |
| [FND-000561](https://shrincs.review/findings/FND-000561/) · `SHRINCS.md` · 2326–2382 | [SHRINCS.md · 2379–2385](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2379-L2385) | The index comment now refers to the specified width. The node calculation still accepts only the two prescribed shapes. |
| [FND-000561](https://shrincs.review/findings/FND-000561/) · `SHRINCS.md` · 2386–2445 | [SHRINCS.md · 2433–2448](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2433-L2448) | The signing input now uses a 32-bit leaf index. Its shape check still excludes custom trees. |
| [FND-000561](https://shrincs.review/findings/FND-000561/) · `SHRINCS.md` · 3111–3134 | [SHRINCS.md · 3136–3158](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3136-L3158) | The selector now returns a 32-bit index and checks balanced capacity directly. It still handles only the two prescribed shapes. |
| [FND-003329](https://shrincs.review/findings/FND-003329/) · `SHRINCS.md` · 2277–2319 | [SHRINCS.md · 2325–2336](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2325-L2336) | The revised index limit leaves open how leaf order could vary by key when the shape, depth and counter are identical. |
| [FND-003329](https://shrincs.review/findings/FND-003329/) · `SHRINCS.md` · 2976–3000 | [SHRINCS.md · 3003–3017](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3003-L3017) | Persistence now comes before computation. Leaf selection still names the counter and tree structure with no separate choice of order. |

## K5

[Review question](state-and-keys.md#k5) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000132](https://shrincs.review/findings/FND-000132/) · `SHRINCS.md` · 362–374 | [SHRINCS.md · 408–416](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L408-L416) | The stateful cost now counts compressions. Repeating the pruning strategy on recovery still leaves compatibility with ordinary signers open. |

## F1

[Review question](claims-and-wording.md#f1) · 5 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000505](https://shrincs.review/findings/FND-000505/) · `SHRINCS.md` · 2974–3000 | [SHRINCS.md · 3016–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3016-L3023) | Persistence now precedes computation and a failed update requires stopping or switching paths. Assess counter integrity under these stronger rules. |
| [FND-000505](https://shrincs.review/findings/FND-000505/) · `SHRINCS.md` · 3090–3137 | [SHRINCS.md · 3136–3158](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3136-L3158) | The selector now returns a 32-bit index and checks the balanced leaf count directly. It checks range without consulting usage history. |
| [FND-000505](https://shrincs.review/findings/FND-000505/) · `SHRINCS.md` · 3357–3364 | [SHRINCS.md · 3384–3389](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3389) | Only the heading changed. The stateful comparison leaves counter integrity to the state rules. Verification alone cannot establish freshness. |
| [FND-000841](https://shrincs.review/findings/FND-000841/) · `SHRINCS.md` · 3357–3365 | [SHRINCS.md · 3384–3389](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3389) | The heading moved down one level. The verification caveat concerns stateless signing and gives no release guidance for a stateful constant-sum fault. |
| [FND-002809](https://shrincs.review/findings/FND-002809/) · `SHRINCS.md` · 3357–3365 | [SHRINCS.md · 3384–3389](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3389) | The heading changed. The stateless verification caveat leaves open whether signers should check the stateful digit sum before release. |
| [FND-004383](https://shrincs.review/findings/FND-004383/) · `SHRINCS.md` · 2974–3000 | [SHRINCS.md · 3016–3021](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3016-L3021) | Persistence now precedes computation and failed updates have an explicit rule. This covers storage without specifying checks during signing. |
| [FND-004383](https://shrincs.review/findings/FND-004383/) · `SHRINCS.md` · 3357–3364 | [SHRINCS.md · 3384–3389](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3389) | The heading changed. The stateful comparison leaves open how to check consistency between the selected leaf and the completed signature. |
| [FND-004383](https://shrincs.review/findings/FND-004383/) · `impl/shrincs.py` · 535–608 | [impl/shrincs.py · 535–561](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L535-L561) | The stateful hash now takes a 32-bit index but retains its eight-byte encoding. This binds the digest to a position at hashing time only. |
| [FND-004383](https://shrincs.review/findings/FND-004383/) · `impl/shrincs.py` · 1260–1316 | [impl/shrincs.py · 1260–1268](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1260-L1268) | The leaf index is now 32 bits. The signer still takes the digest and position separately. The narrower type cannot establish their consistency. |
| [FND-004383](https://shrincs.review/findings/FND-004383/) · `impl/shrincs.py` · 1744–1785 | [impl/shrincs.py · 1743–1756](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1743-L1756) | The counter stays 64 bits and the selected index is now 32 bits. The selector describes a position without guaranteeing its later use. |
| [FND-028940](https://shrincs.review/findings/FND-028940/) · `SHRINCS.md` · 3357–3364 | [SHRINCS.md · 3385–3389](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3385-L3389) | Only the heading changed. The stateless verification caveat gives no guidance on stateful retries. The separate counter rules still apply. |

## F2

[Review question](claims-and-wording.md#f2) · 5 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000842](https://shrincs.review/findings/FND-000842/) · `SHRINCS.md` · 3357–3365 | [SHRINCS.md · 3387](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3387) | The heading changed. Intermediate root comparisons remain examples. The text specifies neither cache size nor how to recompute independently. |
| [FND-001258](https://shrincs.review/findings/FND-001258/) · `SHRINCS.md` · 3357–3365 | [SHRINCS.md · 3384–3387](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3387) | The heading changed. The root example does not define coverage for different signer designs or the final signing layer. |
| [FND-001619](https://shrincs.review/findings/FND-001619/) · `SHRINCS.md` · 3357–3366 | [SHRINCS.md · 3384–3387](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3387) | The heading changed. The examples address intermediate XMSS roots and leave coverage of FORS and transfers between stages unspecified. |
| [FND-028698](https://shrincs.review/findings/FND-028698/) · `SHRINCS.md` · 3357–3365 | [SHRINCS.md · 3384–3387](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3384-L3387) | Only the heading changed. The warning about relying on randomization gives no estimate of its effects at individual layers. |
| [FND-029865](https://shrincs.review/findings/FND-029865/) · `SHRINCS.md` · 3357–3364 | [SHRINCS.md · 3387](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3387) | The heading changed. The examples compare results and make no claim about information leakage when outputs agree. |

## F5

[Review question](claims-and-wording.md#f5) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000014](https://shrincs.review/findings/FND-000014/) · `SHRINCS.md` · 16–23 | [SHRINCS.md · 24–25](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L24-L25) | Only the spelling of SHA-256 changed. The abstract still describes 64 bits of quantum security as a target and the proof as unfinished. |

## E2

[Review question](claims-and-wording.md#e2) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-031462](https://shrincs.review/findings/FND-031462/) · `bip-XXXX.md` · 2521–2536 | [SHRINCS.md · 2551–2557](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2551-L2557) | Only the image path differs between package and source. The text still combines all forest roots. The concern is the figure’s hash label. |
| [FND-033447](https://shrincs.review/findings/FND-033447/) · `bip-XXXX.md` · 418–459 | [SHRINCS.md · 444–485](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L444-L485) | The size correction concerns stateful signatures. The table still gives height 9 per XMSS tree and 45 overall, so only the figure’s notation is in question here. |
| [FND-033447](https://shrincs.review/findings/FND-033447/) · `bip-XXXX/impl/shrincs.py` · 1156–1683 | [impl/shrincs.py · 1634–1638](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1634-L1638) | The edits concern stateful index widths. The stateless caller still passes the FORS public key into the hypertree. The figure could state this more precisely. |

## E4

[Review question](claims-and-wording.md#e4) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000224](https://shrincs.review/findings/FND-000224/) · `SHRINCS.md` · 349–369 | [SHRINCS.md · 362–380](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L362-L380) | The balanced depth limit fell to 32. Of 115 million potential leaves, the largest balanced tree within the example’s budget uses 67,108,864 at depth 26. |
| [FND-002461](https://shrincs.review/findings/FND-002461/) · `SHRINCS.md` · 358–368 | [SHRINCS.md · 370–374](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L370-L374) | The hourly exponent rose from 32 to 33. The two approximate rates are now closer, so the earlier discrepancy no longer applies as stated. |

## E5

[Review question](claims-and-wording.md#e5) · 3 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000221](https://shrincs.review/findings/FND-000221/) · `SHRINCS.md` · 378–385 | [SHRINCS.md · 408–409](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L408-L409) | The unit is now SHA-256 compressions. The remaining omission is that 133,326 is an average for depth 255. |

## E7

[Review question](claims-and-wording.md#e7) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-029756](https://shrincs.review/findings/FND-029756/) · `SHRINCS.md` · 2309–2318 | [SHRINCS.md · 2336–2337](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2336-L2337) | The index bound now uses the configured width. The caveat still warns of impractical depths. The error list makes no runtime guarantee. |

## E8

[Review question](claims-and-wording.md#e8) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-000116](https://shrincs.review/findings/FND-000116/) · `SHRINCS.md` · 2874–2899 | [SHRINCS.md · 3012–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3023) | The revised rules require earlier persistence and add an uppercase MUST for counter integrity. Mixed casing remains, but the old count is stale. |

## E9

[Review question](claims-and-wording.md#e9) · 5 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-028323](https://shrincs.review/findings/FND-028323/) · `SHRINCS.md` · 2979–2996 | [SHRINCS.md · 3003–3019](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3003-L3019) | The rules now require earlier persistence. Counters must still never decrease, a constraint that applies across version changes. |
| [FND-028328](https://shrincs.review/findings/FND-028328/) · `SHRINCS.md` · 1–16 | [SHRINCS.md · 11–16](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L11-L16) | The header adds an assignment date. Draft status and version 0.2.0 remain, with no stated trigger for leaving development. |
| [FND-028856](https://shrincs.review/findings/FND-028856/) · `SHRINCS.md` · 1–15 | [SHRINCS.md · 13–16](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L13-L16) | The assignment date is new. The unchanged discussion date establishes when discussion began without dating individual parameter choices. |

## T4

[Review question](tests-and-tools.md#t4) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-027005](https://shrincs.review/findings/FND-027005/) · `impl/shrincs.py` · 1230–1237 | [impl/shrincs.py · 1231–1235](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1231-L1235) | This internal assertion now follows the 32-bit index limit. Test the separate key generation guard at depths 32 and 33. The former boundary values 64 and 65 are both invalid. |

## V2

[Review question](tests-and-tools.md#v2) · 2 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-029089](https://shrincs.review/findings/FND-029089/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | The regenerated CSV matches the current fingerprint. A copy from the older revision has a different hash and can survive cleanup because the clean target retains generated CSV files. |

## V3

[Review question](tests-and-tools.md#v3) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-002517](https://shrincs.review/findings/FND-002517/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | The hash changed with the deep index widths. Rows 1, 2 and 4 still share a depth-six key absent from the key generation table. This limits traceability across tables. |

## V4

[Review question](tests-and-tools.md#v4) · 5 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-001349](https://shrincs.review/findings/FND-001349/) · `impl/shrincs.py` · 1744–1785 | [impl/shrincs.py · 1743–1756](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1743-L1756) | The selector now returns a 32-bit index while the counter remains 64 bits. The signature field is capped at four bytes, so the old eight-byte expectation is obsolete. |
| [FND-001349](https://shrincs.review/findings/FND-001349/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Restoring four leading zero bytes to each of the last two indexes reproduces the old hash. Current rows exercise widths of one and four bytes, leaving two and three uncovered. |
| [FND-001971](https://shrincs.review/findings/FND-001971/) · `impl/shrincs.py` · 1744–1785 | [impl/shrincs.py · 1773–1780](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1773-L1780) | The balanced comparison changed with the index limit. UXMSS still assigns index zero at its final counter and index one at the preceding counter, both at the same height. |
| [FND-001971](https://shrincs.review/findings/FND-001971/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Only the two deep index encodings changed. No row signs the last UXMSS slot. The depth-255 examples still stop at counter 254. |
| [FND-002164](https://shrincs.review/findings/FND-002164/) · `impl/shrincs.py` · 1206–1258 | [impl/shrincs.py · 1231–1255](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1231-L1255) | Balanced nodes now follow a 32-bit index limit. Depth nine still reaches index 511 and exposes one-byte truncation. Truncating a valid index to four bytes preserves its value. |
| [FND-004473](https://shrincs.review/findings/FND-004473/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Shorter indexes move the grinding field in two rows. The five current counts are 30, 69, 9, 73 and 65. All have a zero high byte. |

## V5

[Review question](tests-and-tools.md#v5) · 5 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-002790](https://shrincs.review/findings/FND-002790/) · `impl/shrincs.py` · 515–606 | [impl/shrincs.py · 535–606](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L535-L606) | Both stateful index parameters narrowed to 32 bits. The hash and HMAC inputs still encode each index in eight bytes, preserving the padding calculation. |
| [FND-002790](https://shrincs.review/findings/FND-002790/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Shorter serialized indexes changed the hash. All six rows still sign the five-byte message hello with an empty context, leaving the reported padding boundaries uncovered. |
| [FND-004647](https://shrincs.review/findings/FND-004647/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Only stateful rows changed. The sole stateless row gives checksums 275, 230, 321, 236 and 235. Bits 5 and 7 still agree in every layer. |
| [FND-006014](https://shrincs.review/findings/FND-006014/) · `vectors/signatures_valid.csv.fp` · 1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | The stateless row survived the width change. Among the 68 observed byte values, 285 pairs with unequal checksum contributions have matching counts within every layer. |
| [FND-031212](https://shrincs.review/findings/FND-031212/) · `vectors/signatures_valid.csv.fp` · 1–1 | [vectors/signatures_valid.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | Only stateful encodings changed. Row 4 still selects leaf 20 with tree bits 36 through 38 clear, so it cannot distinguish the reported masking choices. |

## P1

[Review question](tests-and-tools.md#p1) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-018834](https://shrincs.review/findings/FND-018834/) · `SHRINCS.md` · 2245–2316 | [SHRINCS.md · 2334–2342](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2334-L2342) | Index limits now use the named parameter. The draft still forbids depth-zero trees for signing. A custom depth byte of zero can describe a tree of positive depth. |
| [FND-018834](https://shrincs.review/findings/FND-018834/) · `SHRINCS.md` · 2346–2382 | [SHRINCS.md · 2379–2393](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2379-L2393) | The balanced index comment changed. The documented helper still permits the root position at depth zero and can return a leaf hash. The question concerns its entry conditions. |
| [FND-018834](https://shrincs.review/findings/FND-018834/) · `impl/shrincs.py` · 1206–1258 | [impl/shrincs.py · 1231–1245](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1231-L1245) | The balanced depth check follows the current index limit. The helper still allows depth zero at the root. Public key generation and signing reject that structure. |

## P2

[Review question](tests-and-tools.md#p2) · 3 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-006507](https://shrincs.review/findings/FND-006507/) · `impl/shrincs.py` · 1288–1292 | [impl/shrincs.py · 1288–1296](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1288-L1296) | The balanced limit now follows the 32-bit index width. These assertions check a selected leaf position. Negative counters are already outside the caller’s declared domain. |
| [FND-006507](https://shrincs.review/findings/FND-006507/) · `impl/shrincs.py` · 1744–1786 | [impl/shrincs.py · 1743–1756](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1743-L1756) | The returned index narrowed to 32 bits. The caller still supplies an unsigned 64-bit counter or no counter. Negative values fall outside that contract. |
| [FND-012992](https://shrincs.review/findings/FND-012992/) · `SHRINCS.md` · 1097–1116 | [SHRINCS.md · 1110–1124](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1110-L1124) | The width change concerns the neighboring stateful function. Stateless optional randomness still occupies 16 bytes when supplied. Other lengths fall outside the declared domain. |

## P4

[Review question](tests-and-tools.md#p4) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-030083](https://shrincs.review/findings/FND-030083/) · `SHRINCS.md` · 2958–2998 | [SHRINCS.md · 3012–3023](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3023) | The draft now requires persistence before computing a stateful signature. Restoration without state still requires stateless signing. The separate hypertree algorithm already specifies layer selection. |

## B1

[Review question](tests-and-tools.md#b1) · 4 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-020594](https://shrincs.review/findings/FND-020594/) · `README.md` · 32–35 | [README.md · 32–35](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/README.md#L32-L35) | The output name changed to bip-0363. The README still lists generated files without saying that the packaging recipe first removes the entire local bips directory. |
| [FND-020594](https://shrincs.review/findings/FND-020594/) · `tools/rewrite_bip_links.py` · 4–16 | [tools/rewrite_bip_links.py · 14–16](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/rewrite_bip_links.py#L14-L16) | The helper now targets bip-0363 under bips. This identifies the output location. The Makefile performs the directory removal before the helper runs. |

## B3

[Review question](tests-and-tools.md#b3) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-006104](https://shrincs.review/findings/FND-006104/) · `tools/rewrite_bip_links.py` · 1–29 | [tools/rewrite_bip_links.py · 14–29](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/rewrite_bip_links.py#L14-L29) | The package directory is now bip-0363. The same substitution still scans all text and file operations still run on import. The concern depends on the link forms present. |

## B4

[Review question](tests-and-tools.md#b4) · 6 primary findings

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-007109](https://shrincs.review/findings/FND-007109/) · `impl/meta/stateful_params.py` · 15–93 | [impl/meta/stateful_params.py · 60–78](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateful_params.py#L60-L78) | A new leaf-count helper shifted the lines. The calculator still divides before taking the logarithm, so rounding can erase rare successes at target 431. The specified target 240 is unaffected. |
| [FND-007208](https://shrincs.review/findings/FND-007208/) · `impl/meta/stateful_params.py` · 8–160 | [impl/meta/stateful_params.py · 107–109](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateful_params.py#L107-L109) | Index sizing changed elsewhere. The mean still assumes unlimited grinding attempts. The reported overestimate concerns experimental 16-bit chains and leaves the published four-bit figures unchanged. |
| [FND-023475](https://shrincs.review/findings/FND-023475/) · `impl/meta/stateless_params.py` · whole file | [impl/meta/stateless_params.py · 169–210](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateless_params.py#L169-L210) | The file is unchanged. Rounding can affect experimental XMSS heights of 44 or more. SHRINCS uses height nine and its single outer hash takes the modeled two compressions. |

## B5

[Review question](tests-and-tools.md#b5) · 1 primary finding

| Finding and original location | Relevant lines in this fork | What changed and what remains |
| --- | --- | --- |
| [FND-053029](https://shrincs.review/findings/FND-053029/) · `SHRINCS.md` · 1–40 | [SHRINCS.md · 883–894](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L883-L894) | The cited opening now includes the assigned number and layer. It identifies the destination document. The generated wrapper block is the control for this claim. The generator and hook match the cited files. |
