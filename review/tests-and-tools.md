# Tests, vectors and contributor tools

[Overview](README.md) · [Decisions](decisions.md) · [Cited changes](changes.md) · [Evidence](evidence.md)

Start with the public interface in T1. T2 and T3 need expected values derived independently of the functions under test. Before expanding the shared vectors, define coverage in V1, protect the reference fingerprints in V2 and establish which keys the examples use in V3.

## T1

**Do the tests distinguish the last valid length from the first invalid one?**

On both signing paths, start with a valid signature and a 48-byte key in the [integration tests](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L335-L381). Change only the key length to 47 or 49 bytes and expect rejection [FND-005935](https://shrincs.review/findings/FND-005935/). Sign and verify at 255 context bytes. At 256, expect a signing error and verification failure [FND-015832](https://shrincs.review/findings/FND-015832/). A mismatched context alone could explain rejection. [FND-029681](https://shrincs.review/findings/FND-029681/) duplicates the context report.

## T2

**Would an incorrect WOTS checksum still pass?**

Use [FND-014768](https://shrincs.review/findings/FND-014768/) to compare the [derived constants](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L116-L130), [WOTS-TW checksum digits](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L694-L718) and [WOTS+C sum test](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L825-L853) with independently worked examples. Include one sum of 240 and one nearby rejected sum. [FND-007406](https://shrincs.review/findings/FND-007406/) and [FND-012191](https://shrincs.review/findings/FND-012191/) can guide extra cases if they distinguish results the smaller set misses.

## T3

**What independently establishes the expected FORS public key?**

The [signer](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1634-L1638) relies on the same [recovery function](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1501-L1552) as the verifier. Compare a fixed [FORS node](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1405-L1460) or recovered key with an independently derived value [FND-015244](https://shrincs.review/findings/FND-015244/). [REV-001889](https://shrincs.review/findings/FND-015244/#REV-001889) limits what the reported test runs establish. Consider broader index coverage only if needed, using [FND-005871](https://shrincs.review/findings/FND-005871/), [FND-007622](https://shrincs.review/findings/FND-007622/) and [FND-010299](https://shrincs.review/findings/FND-010299/).

## T4

**Which balanced depths does key generation accept?**

Reframe [FND-027005](https://shrincs.review/findings/FND-027005/) for the current limit of 32. The [refused structures](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L41-L49) already include depth 33 in the [key generation test](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L125-L132). Isolate the depth check from tree construction to cover 32 and 34–255 cheaply. The [leaf selection tests](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/unit/test_leaf_selection.py#L9-L59) exercise a different function. [FND-012662](https://shrincs.review/findings/FND-012662/) and [FND-021733](https://shrincs.review/findings/FND-021733/) concern the former boundary.

## V1

**What would make the shared vector suite complete?**

Turn the [Draft-to-Complete requirement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3411-L3421) into an inventory by algorithm [FND-029674](https://shrincs.review/findings/FND-029674/). Record positive examples, rejection cases, parameter boundaries, independently derived outputs and fixture locations. For each row, ask whether another implementation could reproduce the expected bytes without running the reference tests.

## V2

**Can a reviewer detect changed or stale vectors?**

The [default build](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/Makefile#L8-L10) invokes a generator that [writes the fingerprints](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L8-L16) [FND-028964](https://shrincs.review/findings/FND-028964/). Compare fresh output in a separate directory against the original fingerprints before any intentional update. Check whether [cleanup](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/Makefile#L28-L33) leaves stale generated CSVs when revisions differ [FND-029089](https://shrincs.review/findings/FND-029089/). [REV-005650](https://shrincs.review/findings/FND-029089/#REV-005650), [REV-005655](https://shrincs.review/findings/FND-029089/#REV-005655) and [REV-005670](https://shrincs.review/findings/FND-029089/#REV-005670) narrow that concern to retained files. Protect unrelated files.

## V3

**Where does the depth-six signing key come from?**

Compare the [key generation inputs](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L26-L53) with the [stateful examples](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L71-L102) and [stateless example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L120-L134) byte for byte [FND-002517](https://shrincs.review/findings/FND-002517/). Matching tree depths alone cannot establish key identity. A documented standalone fixture could resolve the question without changing existing signatures. See the narrower reviews [REV-000880](https://shrincs.review/findings/FND-002517/#REV-000880), [REV-000881](https://shrincs.review/findings/FND-002517/#REV-000881) and [REV-000882](https://shrincs.review/findings/FND-002517/#REV-000882).

## V4

**Which stateful boundaries need interoperable examples?**

Compare the [signature examples](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L71-L167) with the [one-to-four-byte index encoding](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1877-L1878) [FND-001349](https://shrincs.review/findings/FND-001349/). Prioritize two- and three-byte widths. Separately check a numerical index above 255 in the [key generation set](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L26-L33) [FND-002164](https://shrincs.review/findings/FND-002164/). Keep only the applicable byte-order cases from [FND-013718](https://shrincs.review/findings/FND-013718/).

Check the [last unbalanced leaf](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L136-L167) [FND-001971](https://shrincs.review/findings/FND-001971/), [first and last balanced leaves](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L104-L118) [FND-028430](https://shrincs.review/findings/FND-028430/) and [first unavailable counter](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1773-L1783) [FND-014268](https://shrincs.review/findings/FND-014268/). For the grinding counter, look for a signature with a nonzero upper byte [FND-004473](https://shrincs.review/findings/FND-004473/). [FND-014608](https://shrincs.review/findings/FND-014608/) suggests an adjacent boundary.

The [later V4 examples](vectors/depth.md) add both minimum-depth keys. The maximum balanced selector is checked at the fork’s limit of 32. A full signature at that limit remains an open test design question.

## V5

**Which stateless inputs distinguish different implementations?**

Vary one input at a time around the [stateless example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L120-L134). Include a nonempty context, supplied randomness [FND-000154](https://shrincs.review/findings/FND-000154/) and a message crossing a SHA-256 padding boundary [FND-002790](https://shrincs.review/findings/FND-002790/). [FND-031319](https://shrincs.review/findings/FND-031319/) repeats earlier coverage concerns. Use [FND-031212](https://shrincs.review/findings/FND-031212/) to check high bits in the [tree and leaf indexes](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1557-L1590). Add checksum examples from [FND-004647](https://shrincs.review/findings/FND-004647/) or [FND-006014](https://shrincs.review/findings/FND-006014/) only if T2 leaves a distinct interoperability question.

## V6

**What should a rejection vector demonstrate?**

Keep the [valid-signature generator](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L169-L180) focused on successful cases. For [FND-028897](https://shrincs.review/findings/FND-028897/), document which [leaf index bound](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1941-L1955) the negative case isolates and why rejection is expected. [FND-033541](https://shrincs.review/findings/FND-033541/) challenges the assumption that every candidate key comes from honest key generation. Specify which key model the case covers before choosing a format.

## P1

**Does the internal node helper require a positive depth?**

[Key generation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1713-L1718) already rejects depth zero. [FND-018834](https://shrincs.review/findings/FND-018834/) concerns direct calls to [the node helper](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1206-L1239). Decide whether the helper deliberately supports a broader domain. An added entry assertion would change the [normative preconditions](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L508-L544). If the broader domain is intentional, retain it.

## P2

**Which inputs must callers validate?**

Compare [seed length](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1687-L1718) and [secret key length](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1785-L1800) [FND-002294](https://shrincs.review/findings/FND-002294/), the [unsigned counter](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1744-L1768) [FND-006507](https://shrincs.review/findings/FND-006507/) and optional randomness [FND-012992](https://shrincs.review/findings/FND-012992/) with the [declared input domains](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L508-L544). If all examples fall outside those domains, treat runtime checks as a separate usability choice. Preserve the behavior of conforming calls.

## P3

**Would earlier rejection save meaningful work?**

For [FND-025983](https://shrincs.review/findings/FND-025983/), compare the [stateless dispatch](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1930-L1933) and [inner length check](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1667-L1673) separately. [REV-004223](https://shrincs.review/findings/FND-025983/#REV-004223) and [REV-004238](https://shrincs.review/findings/FND-025983/#REV-004238) limit the possible savings to wrong-length inputs. Require a measurable benefit and identical acceptance and error behavior before considering a change. [FND-026022](https://shrincs.review/findings/FND-026022/) is a duplicate.

## P4

**Can two implementations derive the same stateless path?**

Trace one fixed digest through the [index split](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1557-L1590) and [hypertree layers](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2092-L2110). [FND-030083](https://shrincs.review/findings/FND-030083/) asks whether a compatibility reminder would help. Weigh the narrower readings in [REV-004997](https://shrincs.review/findings/FND-030083/#REV-004997), [REV-004999](https://shrincs.review/findings/FND-030083/#REV-004999) and [REV-005001](https://shrincs.review/findings/FND-030083/#REV-005001). If the existing rules determine the same tree and leaf at every layer, retain the layout and close the question.

## B1

**Can contributors reproduce the documented workflow safely?**

Check Python requirements separately for [templating](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/README.md#L12-L29) [FND-019372](https://shrincs.review/findings/FND-019372/), lint [FND-034204](https://shrincs.review/findings/FND-034204/) and tests. In a linked worktree, ask Git for the hook location and preserve existing hooks [FND-019831](https://shrincs.review/findings/FND-019831/). The [packaging instructions](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/README.md#L32-L35) should warn that the build replaces the entire `bips/` directory [FND-020594](https://shrincs.review/findings/FND-020594/). Use a disposable copy to check this behavior.

## B2

**Which template markers should be accepted?**

Compare dry-run and generation behavior in the [template parser](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/pydoc_insert.py#L102-L173) for supported whitespace, missing delimiters and mismatched names [FND-006137](https://shrincs.review/findings/FND-006137/). Expect identical text or a clear error in both modes. Require an affected example before attributing stale text to the current document.

## B3

**Which relative paths should packaging rewrite?**

In a disposable output tree, compare [link rewriting](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/rewrite_bip_links.py#L14-L29) on real links and the same literal text inside code examples [FND-006104](https://shrincs.review/findings/FND-006104/). Check that packaged links resolve and examples stay unchanged. Consider file access during module import separately.

## B4

**Do calculator assumptions change a published value?**

Recompute the specified parameters before changing any table. Separate exploratory [WOTS+C calculations](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateful_params.py#L34-L63) [FND-007109](https://shrincs.review/findings/FND-007109/) and [FND-007208](https://shrincs.review/findings/FND-007208/) from the [legacy estimate](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateless_params.py#L283-L291) [FND-007941](https://shrincs.review/findings/FND-007941/). For [parameter validation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateless_params.py#L123-L156) [FND-015217](https://shrincs.review/findings/FND-015217/), apply the limits in [REV-001839](https://shrincs.review/findings/FND-015217/#REV-001839) and [REV-001845](https://shrincs.review/findings/FND-015217/#REV-001845).

Compare [stateless accounting](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/meta/stateless_params.py#L195-L228) with standalone SLH-DSA framing [FND-024966](https://shrincs.review/findings/FND-024966/). [REV-003863](https://shrincs.review/findings/FND-023475/#REV-003863) narrows [FND-023475](https://shrincs.review/findings/FND-023475/) to precision at large heights. Keep these as research questions unless a supported result differs.

## B5

**Can a documentation rebuild silently omit code?**

The [generator](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/pydoc_insert.py#L82-L101) discards whole lines when it removes a docstring or hides a library wrapper body. A shared line can contain the end of the signature or an executable statement. The [hook](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/pre-commit#L11-L18) compares staged text against a second run of that generator. It can reproduce the same omission. See [FND-053029](https://shrincs.review/findings/FND-053029/), [REV-008400](https://shrincs.review/findings/FND-053029/#REV-008400), [REV-008401](https://shrincs.review/findings/FND-053029/#REV-008401) and [REV-008402](https://shrincs.review/findings/FND-053029/#REV-008402).

None of the 47 documented functions uses the affected layouts. [Draft 22](https://github.com/Rob1Ham/shrincs-bip/pull/22) reports a function and line when extraction would lose code. The author can put the affected text on a separate line. Ordinary one-line bodies without docstrings still work. [The five notes](changes.md#b5) explain both checks and their controls. The [hook comparison](refresh.md#b5) separates these cases from [B2](#b2), which handles Markdown delimiters.
