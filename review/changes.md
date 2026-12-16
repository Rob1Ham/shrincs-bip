# Sources on each proposed change

[Report](README.md) · [All decisions](decisions.md) · [Test results](validation.md) · [Machine-readable ranges](data/changes.tsv) · [Saved descriptions](data/proposals.json) · [Saved notes](data/notes.json)

Choose one draft. The first link in each row opens the exact proposed lines. **Note** opens the live inline explanation. Each source link goes to the finding or to a specific review on that finding. The body of each draft also preserves the reasoning and its limits. For older source locations see [changed citations](drift.md).

The 16 descriptions cite 41 distinct findings and 37 individual votes directly. They include all 27 findings assigned to draft questions and all 13 votes that narrow those claims. The [evidence index](evidence.md) includes all 61 votes attached to those 27 findings. The [offline check](data/README.md#check-the-tables-offline) matches each of the 65 inline explanations to a source and a specific range in the corresponding description.

[S1](#s1) · [T1](#t1) · [S2](#s2) · [K1](#k1) · [T2](#t2) · [T3](#t3) · [T4](#t4) · [E3](#e3) · [E4](#e4) · [E5](#e5) · [B1](#b1) · [B2](#b2) · [B3](#b3) · [V2](#v2) · [V3](#v3) · [B5](#b5)

## S1

[2 · Count exhaustion in the wallet storage examples](https://github.com/Rob1Ham/shrincs-bip/pull/2) · [Question](state-and-keys.md#s1) · [Revision `fa646095`](https://github.com/Rob1Ham/shrincs-bip/tree/fa646095af9efcf1f9a5505ec941f63e20099f9b) · [Recorded votes](evidence.md#state-and-storage)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [docs/state.md · 19–20](https://github.com/Rob1Ham/shrincs-bip/blob/fa646095af9efcf1f9a5505ec941f63e20099f9b/docs/state.md#L19-L20) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273074) | Full UXMSS capacity plus exhaustion. [FND-005913](https://shrincs.review/findings/FND-005913/) · [REV-001262](https://shrincs.review/findings/FND-005913/#REV-001262). |
| [docs/state.md · 128–129](https://github.com/Rob1Ham/shrincs-bip/blob/fa646095af9efcf1f9a5505ec941f63e20099f9b/docs/state.md#L128-L129) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273082) | Make the byte budget explicit. [FND-027864](https://shrincs.review/findings/FND-027864/) · [REV-004696](https://shrincs.review/findings/FND-027864/#REV-004696) · [REV-004697](https://shrincs.review/findings/FND-027864/#REV-004697) · [REV-004698](https://shrincs.review/findings/FND-027864/#REV-004698) · [FND-005913](https://shrincs.review/findings/FND-005913/). |
| [docs/state.md · 189–190](https://github.com/Rob1Ham/shrincs-bip/blob/fa646095af9efcf1f9a5505ec941f63e20099f9b/docs/state.md#L189-L190) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273088) | Four usable positions and exhaustion. [FND-005913](https://shrincs.review/findings/FND-005913/) · [REV-001264](https://shrincs.review/findings/FND-005913/#REV-001264). [FND-015848](https://shrincs.review/findings/FND-015848/) · [FND-032524](https://shrincs.review/findings/FND-032524/) |

Additional context and qualifications in the draft include [REV-001261](https://shrincs.review/findings/FND-005913/#REV-001261).

## T1

[3 · Test public key and context length boundaries on both paths](https://github.com/Rob1Ham/shrincs-bip/pull/3) · [Question](tests-and-tools.md#t1) · [Revision `86ad3ffe`](https://github.com/Rob1Ham/shrincs-bip/tree/86ad3ffe8fa998d763d2d02b9802f46db3f41da0) · [Recorded votes](evidence.md#tests)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tests/integration/test_sign_verify.py · 10](https://github.com/Rob1Ham/shrincs-bip/blob/86ad3ffe8fa998d763d2d02b9802f46db3f41da0/tests/integration/test_sign_verify.py#L10) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282203) | Import the documented signing error for the oversized context assertion. [FND-015832](https://shrincs.review/findings/FND-015832/). |
| [tests/integration/test_sign_verify.py · 383–395](https://github.com/Rob1Ham/shrincs-bip/blob/86ad3ffe8fa998d763d2d02b9802f46db3f41da0/tests/integration/test_sign_verify.py#L383-L395) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282209) | Check the last legal context with paired keys, message and signature. [FND-015832](https://shrincs.review/findings/FND-015832/) · [REV-001907](https://shrincs.review/findings/FND-015832/#REV-001907). [FND-029681](https://shrincs.review/findings/FND-029681/) |
| [tests/integration/test_sign_verify.py · 396–400](https://github.com/Rob1Ham/shrincs-bip/blob/86ad3ffe8fa998d763d2d02b9802f46db3f41da0/tests/integration/test_sign_verify.py#L396-L400) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282213) | Check the first illegal context and preserve the distinct error contracts. [FND-015832](https://shrincs.review/findings/FND-015832/) · [REV-001920](https://shrincs.review/findings/FND-015832/#REV-001920). |
| [tests/integration/test_sign_verify.py · 442–448](https://github.com/Rob1Ham/shrincs-bip/blob/86ad3ffe8fa998d763d2d02b9802f46db3f41da0/tests/integration/test_sign_verify.py#L442-L448) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282219) | Change only the length of a known verifying key. [FND-005935](https://shrincs.review/findings/FND-005935/) · [REV-001709](https://shrincs.review/findings/FND-005935/#REV-001709) · [REV-001710](https://shrincs.review/findings/FND-005935/#REV-001710). |

## S2

[4 · Distinguish failed writes from interrupted stateful signing](https://github.com/Rob1Ham/shrincs-bip/pull/4) · [Question](state-and-keys.md#s2) · [Revision `ef8c8d04`](https://github.com/Rob1Ham/shrincs-bip/tree/ef8c8d048964255c49a28996339e63b4124f39ff) · [Recorded votes](evidence.md#state-and-storage)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [docs/state.md · 11](https://github.com/Rob1Ham/shrincs-bip/blob/ef8c8d048964255c49a28996339e63b4124f39ff/docs/state.md#L11) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/4#discussion_r4940501429) | Describe the next slot to reserve, including the effect of an interruption. [FND-034277](https://shrincs.review/findings/FND-034277/) · [REV-007032](https://shrincs.review/findings/FND-034277/#REV-007032) · [FND-005955](https://shrincs.review/findings/FND-005955/). |
| [docs/state.md · 38–39](https://github.com/Rob1Ham/shrincs-bip/blob/ef8c8d048964255c49a28996339e63b4124f39ff/docs/state.md#L38-L39) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/4#discussion_r4940283413) | Serialize requests before reading the counter. [FND-034277](https://shrincs.review/findings/FND-034277/) · [REV-007019](https://shrincs.review/findings/FND-034277/#REV-007019) · [REV-007032](https://shrincs.review/findings/FND-034277/#REV-007032). |
| [docs/state.md · 42–44](https://github.com/Rob1Ham/shrincs-bip/blob/ef8c8d048964255c49a28996339e63b4124f39ff/docs/state.md#L42-L44) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/4#discussion_r4940283418) | Separate a failed write from an interrupted reservation. [FND-034277](https://shrincs.review/findings/FND-034277/) · [FND-028940](https://shrincs.review/findings/FND-028940/) · [REV-005651](https://shrincs.review/findings/FND-028940/#REV-005651) · [REV-005665](https://shrincs.review/findings/FND-028940/#REV-005665). |

## K1

[5 · Name the tree inputs needed to regenerate a key pair](https://github.com/Rob1Ham/shrincs-bip/pull/5) · [Question](state-and-keys.md#k1) · [Revision `225ef0cc`](https://github.com/Rob1Ham/shrincs-bip/tree/225ef0cc0c0ddd4671277cb35b1cdcfd63fc3d40) · [Recorded votes](evidence.md#keys-and-recovery)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [SHRINCS.md · 311–312](https://github.com/Rob1Ham/shrincs-bip/blob/225ef0cc0c0ddd4671277cb35b1cdcfd63fc3d40/SHRINCS.md#L311-L312) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/5#discussion_r4940285167) | Reconstruct the pair through key generation and keep the counter out of recovery. [FND-028562](https://shrincs.review/findings/FND-028562/) · [REV-004764](https://shrincs.review/findings/FND-028562/#REV-004764). |

Additional context and qualifications in the draft include [FND-000004](https://shrincs.review/findings/FND-000004/) · [FND-000018](https://shrincs.review/findings/FND-000018/).

## T2

[6 · Check WOTS checksum digits and constant sums against fixed values](https://github.com/Rob1Ham/shrincs-bip/pull/6) · [Question](tests-and-tools.md#t2) · [Revision `d9f76eed`](https://github.com/Rob1Ham/shrincs-bip/tree/d9f76eed5318a01ae9ca455bf83188318889d1a0) · [Recorded votes](evidence.md#tests)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tests/unit/test_wots_checksums.py · 1–22](https://github.com/Rob1Ham/shrincs-bip/blob/d9f76eed5318a01ae9ca455bf83188318889d1a0/tests/unit/test_wots_checksums.py#L1-L22) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/6#discussion_r4940310306) | Compare both conversions with explicit digits. [FND-014768](https://shrincs.review/findings/FND-014768/) · [REV-002405](https://shrincs.review/findings/FND-014768/#REV-002405) · [FND-004647](https://shrincs.review/findings/FND-004647/). |
| [tests/unit/test_wots_checksums.py · 24–32](https://github.com/Rob1Ham/shrincs-bip/blob/d9f76eed5318a01ae9ca455bf83188318889d1a0/tests/unit/test_wots_checksums.py#L24-L32) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/6#discussion_r4940310313) | Test both sides of 240 and compare ordered digits on success. [FND-014768](https://shrincs.review/findings/FND-014768/) · [FND-012191](https://shrincs.review/findings/FND-012191/) · [FND-007406](https://shrincs.review/findings/FND-007406/). |

## T3

[7 · Check the FORS signature and public key against a worked example](https://github.com/Rob1Ham/shrincs-bip/pull/7) · [Question](tests-and-tools.md#t3) · [Revision `925f7b03`](https://github.com/Rob1Ham/shrincs-bip/tree/925f7b0324016cd1fb0d8ff4f70f4bd0b0e593da) · [Recorded votes](evidence.md#tests)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tests/unit/test_fors.py · 1–21](https://github.com/Rob1Ham/shrincs-bip/blob/925f7b0324016cd1fb0d8ff4f70f4bd0b0e593da/tests/unit/test_fors.py#L1-L21) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/7#discussion_r4940311609) | Select and check the actual signature paths. [FND-015244](https://shrincs.review/findings/FND-015244/) · [REV-001886](https://shrincs.review/findings/FND-015244/#REV-001886) · [REV-001889](https://shrincs.review/findings/FND-015244/#REV-001889). |
| [tests/unit/test_fors.py · 23–25](https://github.com/Rob1Ham/shrincs-bip/blob/925f7b0324016cd1fb0d8ff4f70f4bd0b0e593da/tests/unit/test_fors.py#L23-L25) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/7#discussion_r4940311617) | Check the public key against direct compression of ten roots. [FND-015244](https://shrincs.review/findings/FND-015244/) · [REV-001889](https://shrincs.review/findings/FND-015244/#REV-001889). |

Additional context and qualifications in the draft include [FND-005871](https://shrincs.review/findings/FND-005871/) · [FND-007622](https://shrincs.review/findings/FND-007622/) · [FND-010299](https://shrincs.review/findings/FND-010299/).

## T4

[8 · Test the balanced key generation depth limit without building large trees](https://github.com/Rob1Ham/shrincs-bip/pull/8) · [Question](tests-and-tools.md#t4) · [Revision `97c68a4c`](https://github.com/Rob1Ham/shrincs-bip/tree/97c68a4c957da800277d731e83a2b6e5662f27f1) · [Recorded votes](evidence.md#tests)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tests/unit/test_keygen.py · 1–13](https://github.com/Rob1Ham/shrincs-bip/blob/97c68a4c957da800277d731e83a2b6e5662f27f1/tests/unit/test_keygen.py#L1-L13) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/8#discussion_r4940312837) | Isolate the input check from tree construction. [FND-027005](https://shrincs.review/findings/FND-027005/) · [REV-004398](https://shrincs.review/findings/FND-027005/#REV-004398). |
| [tests/unit/test_keygen.py · 14–21](https://github.com/Rob1Ham/shrincs-bip/blob/97c68a4c957da800277d731e83a2b6e5662f27f1/tests/unit/test_keygen.py#L14-L21) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/8#discussion_r4940312845) | Use the current inclusive range and specific error. [FND-027005](https://shrincs.review/findings/FND-027005/) · [REV-004403](https://shrincs.review/findings/FND-027005/#REV-004403). |

Additional context and qualifications in the draft include [FND-012662](https://shrincs.review/findings/FND-012662/) · [FND-021733](https://shrincs.review/findings/FND-021733/).

## E3

[9 · Include zero depth in the invalid tree description](https://github.com/Rob1Ham/shrincs-bip/pull/9) · [Question](claims-and-wording.md#e3) · [Revision `e533729d`](https://github.com/Rob1Ham/shrincs-bip/tree/e533729dd6f8f36ee591bfd946d2b58dd5421120) · [Recorded votes](evidence.md#explanations-and-figures)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [impl/shrincs.py · 242](https://github.com/Rob1Ham/shrincs-bip/blob/e533729dd6f8f36ee591bfd946d2b58dd5421120/impl/shrincs.py#L242) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/9#discussion_r4940335038) | Name all three conditions in the error description. [FND-000457](https://shrincs.review/findings/FND-000457/). |

## E4

[10 · Reconcile the one-minute key generation example with balanced tree sizes](https://github.com/Rob1Ham/shrincs-bip/pull/10) · [Question](claims-and-wording.md#e4) · [Revision `74be0ae9`](https://github.com/Rob1Ham/shrincs-bip/tree/74be0ae92b1c4f9d0b491a8c22c486f60e41d37f) · [Recorded votes](evidence.md#explanations-and-figures)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [SHRINCS.md · 370–372](https://github.com/Rob1Ham/shrincs-bip/blob/74be0ae92b1c4f9d0b491a8c22c486f60e41d37f/SHRINCS.md#L370-L372) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/10#discussion_r4940336084) | Derive the production rates from 521 compressions per leaf. [FND-002461](https://shrincs.review/findings/FND-002461/) · [REV-000940](https://shrincs.review/findings/FND-002461/#REV-000940). |
| [SHRINCS.md · 374–376](https://github.com/Rob1Ham/shrincs-bip/blob/74be0ae92b1c4f9d0b491a8c22c486f60e41d37f/SHRINCS.md#L374-L376) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/10#discussion_r4940336089) | Charge the internal nodes of one supported tree. [FND-000224](https://shrincs.review/findings/FND-000224/) · [FND-002461](https://shrincs.review/findings/FND-002461/). |
| [SHRINCS.md · 381–382](https://github.com/Rob1Ham/shrincs-bip/blob/74be0ae92b1c4f9d0b491a8c22c486f60e41d37f/SHRINCS.md#L381-L382) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/10#discussion_r4940336092) | Use the same tree for the lifetime calculation. [FND-000224](https://shrincs.review/findings/FND-000224/) · [FND-002461](https://shrincs.review/findings/FND-002461/). [FND-000268](https://shrincs.review/findings/FND-000268/) |

## E5

[11 · Distinguish verification bounds and average signing cost](https://github.com/Rob1Ham/shrincs-bip/pull/11) · [Question](claims-and-wording.md#e5) · [Revision `8873519b`](https://github.com/Rob1Ham/shrincs-bip/tree/8873519b3a650549b9d30757cae431dee042e14b) · [Recorded votes](evidence.md#explanations-and-figures)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [SHRINCS.md · 111](https://github.com/Rob1Ham/shrincs-bip/blob/8873519b3a650549b9d30757cae431dee042e14b/SHRINCS.md#L111) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/11#discussion_r4940337281) | Describe the table as a range of bounds. [FND-000231](https://shrincs.review/findings/FND-000231/). |
| [SHRINCS.md · 118–121](https://github.com/Rob1Ham/shrincs-bip/blob/8873519b3a650549b9d30757cae431dee042e14b/SHRINCS.md#L118-L121) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/11#discussion_r4940337288) | Explain where the extremes come from. [FND-000231](https://shrincs.review/findings/FND-000231/). |
| [SHRINCS.md · 410–412](https://github.com/Rob1Ham/shrincs-bip/blob/8873519b3a650549b9d30757cae431dee042e14b/SHRINCS.md#L410-L412) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/11#discussion_r4940337297) | Identify the depth, average and cache assumptions. [FND-000221](https://shrincs.review/findings/FND-000221/). |
| [impl/meta/__init__.py · 74](https://github.com/Rob1Ham/shrincs-bip/blob/8873519b3a650549b9d30757cae431dee042e14b/impl/meta/__init__.py#L74) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/11#discussion_r4940337307) | Name the numerator, denominator and operation correctly. [FND-015662](https://shrincs.review/findings/FND-015662/) · [REV-001922](https://shrincs.review/findings/FND-015662/#REV-001922). |

## B1

[12 · Document tool versions, hook location and packaging side effects](https://github.com/Rob1Ham/shrincs-bip/pull/12) · [Question](tests-and-tools.md#b1) · [Revision `85f4026b`](https://github.com/Rob1Ham/shrincs-bip/tree/85f4026b75daa196daeb634d5bef094e202c6a8a) · [Recorded votes](evidence.md#contributor-tools)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [README.md · 12–20](https://github.com/Rob1Ham/shrincs-bip/blob/85f4026b75daa196daeb634d5bef094e202c6a8a/README.md#L12-L20) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/12#discussion_r4940338632) | State the separate tool assumptions. [FND-019372](https://shrincs.review/findings/FND-019372/) · [REV-003056](https://shrincs.review/findings/FND-019372/#REV-003056) · [FND-034204](https://shrincs.review/findings/FND-034204/) · [REV-007005](https://shrincs.review/findings/FND-034204/#REV-007005). |
| [README.md · 35–38](https://github.com/Rob1Ham/shrincs-bip/blob/85f4026b75daa196daeb634d5bef094e202c6a8a/README.md#L35-L38) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/12#discussion_r4940338639) | Locate the optional hook through Git. [FND-019831](https://shrincs.review/findings/FND-019831/) · [REV-002636](https://shrincs.review/findings/FND-019831/#REV-002636). |
| [README.md · 43–45](https://github.com/Rob1Ham/shrincs-bip/blob/85f4026b75daa196daeb634d5bef094e202c6a8a/README.md#L43-L45) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/12#discussion_r4940338644) | Warn before a build replaces the output directory. [FND-020594](https://shrincs.review/findings/FND-020594/) · [REV-004683](https://shrincs.review/findings/FND-020594/#REV-004683). |

## B2

[13 · Check template delimiter pairs and spaced values consistently](https://github.com/Rob1Ham/shrincs-bip/pull/13) · [Question](tests-and-tools.md#b2) · [Revision `690ec980`](https://github.com/Rob1Ham/shrincs-bip/tree/690ec980471bad22430cbdd0a6c1b14e6d2272d5) · [Recorded votes](evidence.md#contributor-tools)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tools/pydoc_insert.py · 104–122](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tools/pydoc_insert.py#L104-L122) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402740) | Keep constant names paired and give both block types a common stopping rule. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tools/pydoc_insert.py · 138–141](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tools/pydoc_insert.py#L138-L141) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402745) | Normalize whitespace for matching only. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tools/pydoc_insert.py · 147](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tools/pydoc_insert.py#L147) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402751) | Check the address block end the same way. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tools/pydoc_insert.py · 161–165](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tools/pydoc_insert.py#L161-L165) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402754) | Match the DOC name and flag unexpected block delimiters. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tools/pydoc_insert.py · 167–172](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tools/pydoc_insert.py#L167-L172) | [Note 5](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402759) | Account for every inline marker before writing the line. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tests/unit/test_pydoc_insert.py · 1–25](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tests/unit/test_pydoc_insert.py#L1-L25) | [Note 6](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402764) | Run the command in an isolated copy. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tests/unit/test_pydoc_insert.py · 27–43](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tests/unit/test_pydoc_insert.py#L27-L43) | [Note 7](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402769) | Check adjacent values, padded markers and preview parity. [FND-006137](https://shrincs.review/findings/FND-006137/). |
| [tests/unit/test_pydoc_insert.py · 45–60](https://github.com/Rob1Ham/shrincs-bip/blob/690ec980471bad22430cbdd0a6c1b14e6d2272d5/tests/unit/test_pydoc_insert.py#L45-L60) | [Note 8](https://github.com/Rob1Ham/shrincs-bip/pull/13#discussion_r4940402776) | Require a clear failure and unchanged input for malformed markers. [FND-006137](https://shrincs.review/findings/FND-006137/). |

## B3

GitHub highlights lines 30–35 for note 3 after a follow-up commit. Lines 30 and 31 are blank. The permalink below points to the function on lines 32–35.

[14 · Preserve code examples when rewriting packaged asset links](https://github.com/Rob1Ham/shrincs-bip/pull/14) · [Question](tests-and-tools.md#b3) · [Revision `243ee9c0`](https://github.com/Rob1Ham/shrincs-bip/tree/243ee9c0f781d1d43023006a87e285da1c39f5c6) · [Recorded votes](evidence.md#contributor-tools)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tools/rewrite_bip_links.py · 6–9](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tools/rewrite_bip_links.py#L6-L9) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404221) | Name the supported forms explicitly. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tools/rewrite_bip_links.py · 18–27](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tools/rewrite_bip_links.py#L18-L27) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404227) | Distinguish escaped backticks, unmatched runs and complete code spans before matching a destination. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tools/rewrite_bip_links.py · 32–35](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tools/rewrite_bip_links.py#L32-L35) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404231) | Keep a matched code span intact. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tools/rewrite_bip_links.py · 38–51](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tools/rewrite_bip_links.py#L38-L51) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404235) | Track top-level backtick and tilde fences across lines. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tools/rewrite_bip_links.py · 54–56](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tools/rewrite_bip_links.py#L54-L56) | [Note 5](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404241) | Restrict package I/O to command execution. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tests/unit/test_rewrite_bip_links.py · 1–19](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tests/unit/test_rewrite_bip_links.py#L1-L19) | [Note 6](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404245) | Check intended rewrites, excluded paths and a second pass. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tests/unit/test_rewrite_bip_links.py · 21–37](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tests/unit/test_rewrite_bip_links.py#L21-L37) | [Note 7](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940404252) | Keep example text literal beside real asset links. [FND-006104](https://shrincs.review/findings/FND-006104/). |
| [tests/unit/test_rewrite_bip_links.py · 39–50](https://github.com/Rob1Ham/shrincs-bip/blob/243ee9c0f781d1d43023006a87e285da1c39f5c6/tests/unit/test_rewrite_bip_links.py#L39-L50) | [Note 8](https://github.com/Rob1Ham/shrincs-bip/pull/14#discussion_r4940503501) | Check escaped and unmatched delimiters beside a real link and a literal example. [FND-006104](https://shrincs.review/findings/FND-006104/). |

## V2

[15 · Check test vectors without overwriting the expected fingerprints](https://github.com/Rob1Ham/shrincs-bip/pull/15) · [Question](tests-and-tools.md#v2) · [Revision `f8019e11`](https://github.com/Rob1Ham/shrincs-bip/tree/f8019e11e7a9f331a3998f53b5319ce502ccd9f7) · [Recorded votes](evidence.md#vectors)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [Makefile · 6–8](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/Makefile#L6-L8) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412749) | Make the default target check fingerprints. [FND-028964](https://shrincs.review/findings/FND-028964/) · [REV-005648](https://shrincs.review/findings/FND-028964/#REV-005648). |
| [Makefile · 28–29](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/Makefile#L28-L29) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412755) | Expose the comparison separately from refresh. [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/). |
| [tools/gen_test_vectors.py · 35](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/gen_test_vectors.py#L35) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412761) | Allow an isolated key fixture destination. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tools/gen_test_vectors.py · 48](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/gen_test_vectors.py#L48) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412767) | Use that destination for key bytes and their sidecar. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tools/gen_test_vectors.py · 169](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/gen_test_vectors.py#L169) | [Note 5](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412768) | Give signing examples the same destination option. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tools/gen_test_vectors.py · 196](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/gen_test_vectors.py#L196) | [Note 6](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412776) | Keep signature writes in the selected directory. [FND-028964](https://shrincs.review/findings/FND-028964/) · [REV-005657](https://shrincs.review/findings/FND-028964/#REV-005657). |
| [tools/gen_test_vectors.py · 203–206](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/gen_test_vectors.py#L203-L206) | [Note 7](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412777) | Send both tables to the same run directory. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tools/check_vectors.py · 1–20](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/check_vectors.py#L1-L20) | [Note 8](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412781) | Check for both missing and unexpected tables. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tools/check_vectors.py · 21–30](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/check_vectors.py#L21-L30) | [Note 9](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412785) | Compare expected hashes and optional local copies independently. [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/) · [REV-005655](https://shrincs.review/findings/FND-029089/#REV-005655). |
| [tools/check_vectors.py · 33–38](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tools/check_vectors.py#L33-L38) | [Note 10](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412789) | Run generation in temporary storage and surface every mismatch. [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/). |
| [tests/unit/test_vector_check.py · 1–31](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tests/unit/test_vector_check.py#L1-L31) | [Note 11](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412794) | Distinguish checkout newlines in digest text from a byte change in CSV data. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [tests/unit/test_vector_check.py · 33–40](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tests/unit/test_vector_check.py#L33-L40) | [Note 12](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412797) | Check a retained CSV without sweeping unrelated files. [FND-029089](https://shrincs.review/findings/FND-029089/) · [REV-005650](https://shrincs.review/findings/FND-029089/#REV-005650) · [REV-005670](https://shrincs.review/findings/FND-029089/#REV-005670). |
| [tests/unit/test_vector_check.py · 42–47](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/tests/unit/test_vector_check.py#L42-L47) | [Note 13](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412801) | Exercise both directions of a missing pair. [FND-028964](https://shrincs.review/findings/FND-028964/). |
| [vectors/README.md · 1–7](https://github.com/Rob1Ham/shrincs-bip/blob/f8019e11e7a9f331a3998f53b5319ce502ccd9f7/vectors/README.md#L1-L7) | [Note 14](https://github.com/Rob1Ham/shrincs-bip/pull/15#discussion_r4940412805) | Document the new default, stale data recovery and intentional refresh. [FND-028964](https://shrincs.review/findings/FND-028964/) · [FND-029089](https://shrincs.review/findings/FND-029089/) · [REV-005655](https://shrincs.review/findings/FND-029089/#REV-005655). |

## V3

[16 · Reproduce the signing examples’ second depth-6 key in the keygen table](https://github.com/Rob1Ham/shrincs-bip/pull/16) · [Question](tests-and-tools.md#v3) · [Revision `2109bb08`](https://github.com/Rob1Ham/shrincs-bip/tree/2109bb08fbb31246481696498f6637ddbce52447) · [Recorded votes](evidence.md#vectors)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tools/gen_test_vectors.py · 33–34](https://github.com/Rob1Ham/shrincs-bip/blob/2109bb08fbb31246481696498f6637ddbce52447/tools/gen_test_vectors.py#L33-L34) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/16#discussion_r4940414275) | Append the distinct key shared by signing rows 1, 2 and 4. [FND-002517](https://shrincs.review/findings/FND-002517/) · [REV-000880](https://shrincs.review/findings/FND-002517/#REV-000880) · [REV-000882](https://shrincs.review/findings/FND-002517/#REV-000882). |
| [vectors/keygen.csv.fp · 1](https://github.com/Rob1Ham/shrincs-bip/blob/2109bb08fbb31246481696498f6637ddbce52447/vectors/keygen.csv.fp#L1) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/16#discussion_r4940414278) | Pin the one intentional table change. [FND-002517](https://shrincs.review/findings/FND-002517/) · [REV-000881](https://shrincs.review/findings/FND-002517/#REV-000881). |

## B5

[22 · Reject function layouts that would omit code from the generated specification](https://github.com/Rob1Ham/shrincs-bip/pull/22) · [Question](tests-and-tools.md#b5) · [Revision `88b85c97`](https://github.com/Rob1Ham/shrincs-bip/tree/88b85c97a02a3ada8bf62f9f0077ed46c8432da5) · [Recorded votes](evidence.md#contributor-tools)

| Proposed lines | Inline note | Reason and sources |
| --- | --- | --- |
| [tools/pydoc_insert.py · 85–91](https://github.com/Rob1Ham/shrincs-bip/blob/88b85c97a02a3ada8bf62f9f0077ed46c8432da5/tools/pydoc_insert.py#L85-L91) | [Note 1](https://github.com/Rob1Ham/shrincs-bip/pull/22#discussion_r4946565326) | Keep the end of a signature when omitting a docstring or a wrapper body. [FND-053029](https://shrincs.review/findings/FND-053029/) · [REV-008400](https://shrincs.review/findings/FND-053029/#REV-008400) · [REV-008401](https://shrincs.review/findings/FND-053029/#REV-008401). |
| [tools/pydoc_insert.py · 93–96](https://github.com/Rob1Ham/shrincs-bip/blob/88b85c97a02a3ada8bf62f9f0077ed46c8432da5/tools/pydoc_insert.py#L93-L96) | [Note 2](https://github.com/Rob1Ham/shrincs-bip/pull/22#discussion_r4946565349) | Protect a statement on the final docstring line. [FND-053029](https://shrincs.review/findings/FND-053029/) · [REV-008400](https://shrincs.review/findings/FND-053029/#REV-008400). |
| [tests/unit/test_doc_layout.py · 1–30](https://github.com/Rob1Ham/shrincs-bip/blob/88b85c97a02a3ada8bf62f9f0077ed46c8432da5/tests/unit/test_doc_layout.py#L1-L30) | [Note 3](https://github.com/Rob1Ham/shrincs-bip/pull/22#discussion_r4946565358) | Exercise the command on an isolated source file. [FND-053029](https://shrincs.review/findings/FND-053029/) · [REV-008402](https://shrincs.review/findings/FND-053029/#REV-008402). |
| [tests/unit/test_doc_layout.py · 32–45](https://github.com/Rob1Ham/shrincs-bip/blob/88b85c97a02a3ada8bf62f9f0077ed46c8432da5/tests/unit/test_doc_layout.py#L32-L45) | [Note 4](https://github.com/Rob1Ham/shrincs-bip/pull/22#discussion_r4946565372) | Reject five lossy layouts in normal and preview runs. [FND-053029](https://shrincs.review/findings/FND-053029/) · [REV-008401](https://shrincs.review/findings/FND-053029/#REV-008401) · [REV-008402](https://shrincs.review/findings/FND-053029/#REV-008402). |
| [tests/unit/test_doc_layout.py · 47–55](https://github.com/Rob1Ham/shrincs-bip/blob/88b85c97a02a3ada8bf62f9f0077ed46c8432da5/tests/unit/test_doc_layout.py#L47-L55) | [Note 5](https://github.com/Rob1Ham/shrincs-bip/pull/22#discussion_r4946565388) | Keep representable functions and the signature-only wrapper. [FND-053029](https://shrincs.review/findings/FND-053029/) · [REV-008401](https://shrincs.review/findings/FND-053029/#REV-008401). |

The separate marker checks in [B2](#b2) address [FND-006137](https://shrincs.review/findings/FND-006137/). The [refresh notes](refresh.md#b5) explain why these changes can be assessed independently.
