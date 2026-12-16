# Two independent proposals

[Overview](README.md) · [Evidence index](evidence.md)

These notes compare [the reviewed commit](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439) with two independent drafts. The tables refer to the **original** lines. The notes on the new lines are linked below.

| Fork draft | Inline evidence on the proposed change |
| --- | --- |
| [2 · Storage sizing](https://github.com/Rob1Ham/shrincs-bip/pull/2) | [Full range](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273074) · [Packing](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273082) · [Four slots](https://github.com/Rob1Ham/shrincs-bip/pull/2#discussion_r4940273088) |
| [3 · Input boundaries](https://github.com/Rob1Ham/shrincs-bip/pull/3) | [Error type](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282203) · [255 bytes](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282209) · [256 bytes](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282213) · [Key length](https://github.com/Rob1Ham/shrincs-bip/pull/3#discussion_r4940282219) |

## S1

### Count exhaustion in the wallet storage examples

**Decision.** Should the [state guide](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L10-L14) give self-contained storage estimates, or explicitly place the exhaustion flag elsewhere? The first option makes all three examples checkable with one rule. Either option leaves storage format, signing, verification and signature bytes unchanged.

[FND-005913](https://shrincs.review/findings/FND-005913/) (R1, medium) addresses the two sizing statements. [REV-001261](https://shrincs.review/findings/FND-005913/#REV-001261) records prior work on the same point. [FND-027864](https://shrincs.review/findings/FND-027864/) (R1, informational) concerns the packing assumption. [REV-004696](https://shrincs.review/findings/FND-027864/#REV-004696), [REV-004697](https://shrincs.review/findings/FND-027864/#REV-004697) and [REV-004698](https://shrincs.review/findings/FND-027864/#REV-004698) narrow its scope. The guide can use an illustrative packing rate without specifying a wallet format.

Let `N` count usable positions after applying both [tree capacity](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2267-L2271) and the [signer's limit](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3003-L3007). A single fixed-width field needs to distinguish positions 0 through `N−1` and exhaustion. The minimum width is `ceil(log2(N+1))` bits. A separate durable exhaustion record or compression across keys changes that accounting.

| Usable positions | Conditions including exhaustion | Minimum bits in one field |
| ---: | ---: | ---: |
| 1 | 2 | 1 |
| 4 | 5 | 3 |
| 255 | 256 | 8 |
| 256 | 257 | 9 |

### S1 line notes

| Location | Why this particular change belongs here |
| --- | --- |
| [State guide, lines 18–19](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L18-L19) | One bit works for one use. With all 256 positions available at UXMSS depth 255, a single byte needs a separate exhaustion indicator. Nine bits suffice for a self-contained field. See [FND-005913](https://shrincs.review/findings/FND-005913/) and [REV-001262](https://shrincs.review/findings/FND-005913/#REV-001262). |
| [Packing, lines 112–127](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L112-L127) | The 27 hashes still follow from 32 records per leaf and 2³² keys. Thirty-two nine-bit fields need 36 bytes before overhead. For a 32-byte packet, 32 self-contained one-byte fields work if each key has at most 255 usable positions. Make the assumption explicit or retain a purely illustrative rate. See [FND-027864](https://shrincs.review/findings/FND-027864/), [REV-004698](https://shrincs.review/findings/FND-027864/#REV-004698) and [FND-005913](https://shrincs.review/findings/FND-005913/). |
| [Four uses, lines 186–187](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L186-L187) | The states are 0, 1, 2, 3 and exhausted. Preserve the surrounding address-use advice. See [FND-005913](https://shrincs.review/findings/FND-005913/) and [REV-001264](https://shrincs.review/findings/FND-005913/#REV-001264). [FND-015848](https://shrincs.review/findings/FND-015848/) and [FND-032524](https://shrincs.review/findings/FND-032524/) are duplicates. |

**Review check.** Trace the last two reservations and a restart immediately after the final durable write. Compare with the [persistence rule](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023). If the packing example is clear enough as written, drop that edit. The draft changes only `docs/state.md`. The packaged guide matched it byte for byte.

## T1

### Exercise public key and context length boundaries

**Decision.** Would deterministic boundary tests add coverage beyond the existing [random key and context cases](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/fuzz/test_fuzz.py#L91-L110), [oversized signing contexts](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/fuzz/test_fuzz.py#L213-L223) and [short-context tests](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L364-L381)? The length checks are present. [FND-005935](https://shrincs.review/findings/FND-005935/) and [FND-015832](https://shrincs.review/findings/FND-015832/) are R1 informational reports about what the suite can detect. [FND-029681](https://shrincs.review/findings/FND-029681/) duplicates the context report.

### T1 line notes

| Related tests at the base | Expected observation and rationale |
| --- | --- |
| [Near the paired integration cases, lines 335–361](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L335-L361) | On each path, verify a valid signature with its 48-byte key first. Truncate one byte, then separately append one byte to the original key. Both variants must fail. The 49-byte case keeps the entire valid key as a prefix. See [FND-005935](https://shrincs.review/findings/FND-005935/) and the [key contract](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1906-L1919). |
| [Context binding, lines 364–381](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L364-L381) | Sign and verify with a matching 255-byte context on both paths. This detects rejecting the last legal length. See [FND-015832](https://shrincs.review/findings/FND-015832/) and the [signing check](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1832-L1833). |
| [Same test, first invalid length](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L364-L381) | At 256 bytes expect `Err(ContextTooLong())` when signing and `False` when verifying. A changed context can itself explain rejection. This negative control alone cannot isolate the [verifier guard](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1915-L1916). See [FND-015832](https://shrincs.review/findings/FND-015832/). |

**Review check.** Point out any equivalent passing control already in the suite. The draft uses separate stateful positions for distinct signing inputs. The focused tests, all 61 tests and lint passed. Both generated CSV files were unchanged. The test runs were not controlled timing comparisons.
