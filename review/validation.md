# What was tested

[Report](README.md) · [All inline sources](changes.md) · [Evidence and limits](data/README.md)

On 16 December 2026 UTC, the [fork at `c0cccc61`](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439) passed 59 tests. **All 16 draft revisions passed their individual suites.** Combining their changes in a disposable directory produced 77 passing tests, with no merge or change to the comparison base. Results below are local runs with Python 3.13.5 and mypy 1.19.0. They are independent of the site's review outcomes.

## Per draft

Each row links the exact head tested. All passed two stable template passes, the full test suite, `make lint`, package checks and vector generation in isolation. The package check verified 11 files, ten rewritten asset paths and matching source bytes after undoing those prefixes. Each asset matched the corresponding proposal file. The two generated CSVs matched the base byte for byte except for the intentional key table addition in V3. The project lint target checks `impl` and `tests`. It does not cover every developer tool.

| Draft | Tested revision | Tests passed | Specific evidence |
| --- | --- | ---: | --- |
| [2 · S1](https://github.com/Rob1Ham/shrincs-bip/pull/2) · [Notes](changes.md#s1) | [`fa646095af`](https://github.com/Rob1Ham/shrincs-bip/tree/fa646095af9efcf1f9a5505ec941f63e20099f9b) | 59 | Five selector tests and explicit counts for 1, 4, 255 and 256 positions. |
| [3 · T1](https://github.com/Rob1Ham/shrincs-bip/pull/3) · [Notes](changes.md#t1) | [`86ad3ffe8f`](https://github.com/Rob1Ham/shrincs-bip/tree/86ad3ffe8fa998d763d2d02b9802f46db3f41da0) | 61 | 47, 48 and 49 key bytes, and contexts of 255 and 256 bytes on both paths. |
| [4 · S2](https://github.com/Rob1Ham/shrincs-bip/pull/4) · [Notes](changes.md#s2) | [`ef8c8d0489`](https://github.com/Rob1Ham/shrincs-bip/tree/ef8c8d048964255c49a28996339e63b4124f39ff) | 59 | Failed commit, interruption after commitment and final reservation traced against the rules. |
| [5 · K1](https://github.com/Rob1Ham/shrincs-bip/pull/5) · [Notes](changes.md#k1) | [`225ef0cc0c`](https://github.com/Rob1Ham/shrincs-bip/tree/225ef0cc0c0ddd4671277cb35b1cdcfd63fc3d40) | 59 | Six key tests and regeneration with different structures under one public test seed. |
| [6 · T2](https://github.com/Rob1Ham/shrincs-bip/pull/6) · [Notes](changes.md#t2) | [`d9f76eed53`](https://github.com/Rob1Ham/shrincs-bip/tree/d9f76eed5318a01ae9ca455bf83188318889d1a0) | 61 | Fixed WOTS-TW digits plus WOTS+C sums immediately below, at and above 240. |
| [7 · T3](https://github.com/Rob1Ham/shrincs-bip/pull/7) · [Notes](changes.md#t3) | [`925f7b0324`](https://github.com/Rob1Ham/shrincs-bip/tree/925f7b0324016cd1fb0d8ff4f70f4bd0b0e593da) | 60 | FORS signature digest and 16-byte public key checked against a separate construction. |
| [8 · T4](https://github.com/Rob1Ham/shrincs-bip/pull/8) · [Notes](changes.md#t4) | [`97c68a4c95`](https://github.com/Rob1Ham/shrincs-bip/tree/97c68a4c957da800277d731e83a2b6e5662f27f1) | 60 | Isolated the balanced-depth guard from expensive tree generation. |
| [9 · E3](https://github.com/Rob1Ham/shrincs-bip/pull/9) · [Notes](changes.md#e3) | [`e533729dd6`](https://github.com/Rob1Ham/shrincs-bip/tree/e533729dd6f8f36ee591bfd946d2b58dd5421120) | 59 | The only implementation edit is an error description. Return values are unchanged. |
| [10 · E4](https://github.com/Rob1Ham/shrincs-bip/pull/10) · [Notes](changes.md#e4) | [`74be0ae92b`](https://github.com/Rob1Ham/shrincs-bip/tree/74be0ae92b1c4f9d0b491a8c22c486f60e41d37f) | 59 | Depth 26 fits the assumed minute. Depth 27 takes about 70 seconds before non-hash costs. |
| [11 · E5](https://github.com/Rob1Ham/shrincs-bip/pull/11) · [Notes](changes.md#e5) | [`8873519b3a`](https://github.com/Rob1Ham/shrincs-bip/tree/8873519b3a650549b9d30757cae431dee042e14b) | 59 | All 481 checksum sums and 255 depths checked. Executable expressions are unchanged. |
| [12 · B1](https://github.com/Rob1Ham/shrincs-bip/pull/12) · [Notes](changes.md#b1) | [`85f4026b75`](https://github.com/Rob1Ham/shrincs-bip/tree/85f4026b75daa196daeb634d5bef094e202c6a8a) | 59 | Confirmed the hook path in a linked worktree and the removal of a disposable build marker. |
| [13 · B2](https://github.com/Rob1Ham/shrincs-bip/pull/13) · [Notes](changes.md#b2) | [`690ec98047`](https://github.com/Rob1Ham/shrincs-bip/tree/690ec980471bad22430cbdd0a6c1b14e6d2272d5) | 61 | Preview and write modes on spaced values and six invalid inputs. |
| [14 · B3](https://github.com/Rob1Ham/shrincs-bip/pull/14) · [Notes](changes.md#b3) | [`243ee9c0f7`](https://github.com/Rob1Ham/shrincs-bip/tree/243ee9c0f781d1d43023006a87e285da1c39f5c6) | 63 | Four packaging tests, including escaped backticks, and two byte-identical package builds. |
| [15 · V2](https://github.com/Rob1Ham/shrincs-bip/pull/15) · [Notes](changes.md#v2) | [`f8019e11e7`](https://github.com/Rob1Ham/shrincs-bip/tree/f8019e11e7a9f331a3998f53b5319ce502ccd9f7) | 63 | A stale CSV and a changed fingerprint raised distinct errors. All local files were preserved. |
| [16 · V3](https://github.com/Rob1Ham/shrincs-bip/pull/16) · [Notes](changes.md#v3) | [`2109bb08fb`](https://github.com/Rob1Ham/shrincs-bip/tree/2109bb08fbb31246481696498f6637ddbce52447) | 59 | The original six key rows remain an exact byte prefix. The signature CSV is unchanged. |
| [22 · B5](https://github.com/Rob1Ham/shrincs-bip/pull/22) · [Notes](changes.md#b5) | [`88b85c97a0`](https://github.com/Rob1Ham/shrincs-bip/tree/88b85c97a02a3ada8bf62f9f0077ed46c8432da5) | 61 | Five layouts in both modes, three positive controls and [28 isolated hook runs](refresh.md#b5). |

## Combined build

The 16 branches all start at `review-base`. In a disposable copy of that base, combine the files from the heads above. Four files have more than one contributor. For `docs/state.md` combine S1 with S2, for `SHRINCS.md` combine K1, E4 and E5, for `tools/gen_test_vectors.py` combine V2 with V3, and for `tools/pydoc_insert.py` combine B2 with B5. A three-way text comparison against the same base combined each without a conflict. The resulting 20 changed files describe a compatibility experiment. A reviewer can select any individual draft.

Two template passes left the combined specification unchanged. `make all PYTHON=python3.13` passed 77 tests, mypy over 26 source files, template generation, the proposed vector check and packaging. It wrote no local CSVs and preserved the intended fingerprints. The packaged state guide and implementation matched the inputs and excluded the report. The [key table change](changes.md#v3) deliberately makes an old copy of the key CSV stale. The [new check](changes.md#v2) reports that condition if the copy remains after switching branches.

### Reproduce the combination

The export command below reproduced the combined build. The two test runs took 259.000 and 250.474 seconds. All 77 tests passed each time. Both packages contained the same 11 files byte for byte and the second build preserved the specification and both vector fingerprints.

From a full local checkout of the report branch with the 16 proposal commits available, run [the comparison](checks/combined.py). It reads local Git objects, combines the overlapping files in draft order and checks the SHA-256 of all 20 changed files against the [tested copies](checks/combined.tsv). It leaves branches and the index untouched. Git 2.50.1 and Python 3.13.5 were used. No command below fetches a branch or posts a review.

```sh
python3.13 -B -I -S review/checks/combined.py
```

To repeat the build, export a fresh copy outside the checkout. The second step below runs the proposed code, so review the drafts first. The export has no Git metadata. The example leaves the copy under the temporary directory printed by the script.

```sh
scratch=$(mktemp -d) &&
python3.13 -B -I -S review/checks/combined.py --export "$scratch/combined" &&
make -C "$scratch/combined" all PYTHON=python3.13
```

## Reproduce a single result

Start in a **disposable checkout of a tested revision**. The existing package recipe removes `bips/` before rebuilding. The existing vector generator rewrites both fingerprints. For a comparison with the checked-out bytes, preserve those expectations before invoking that generator.

```sh
make template PYTHON=python3.13
git diff --exit-code -- SHRINCS.md
make test PYTHON=python3.13
make lint
make bip-shrincs PYTHON=python3.13
make vectors PYTHON=python3.13
git diff --exit-code -- vectors/keygen.csv.fp vectors/signatures_valid.csv.fp
```

For V2, also run `make check-vectors PYTHON=python3.13` on a clean checkout **before** any refresh. Matching the checked-out digest shows reproducibility. It cannot establish the correctness of the generating algorithm.

## Reproduce the report checks

Use the root of the `bip-363-review` branch for these commands. The report uses standard Python modules, public test data and the pinned fork sources. Git is needed only for the combination and the optional [proposal diff check](data/README.md#check-the-tables-offline). The project lint target omits the report. A separate `mypy --check-untyped-defs --explicit-package-bases review/` run passed for all ten scripts.

| Run with `python3.13 -B -I -S` | What the result establishes |
| --- | --- |
| [`review/data/verify.py`](data/verify.py) | Checks the source tables, [draft descriptions](data/proposals.json), [saved comments](data/notes.json), citations, file hashes and assignments. Add `--diffs` with the local proposal objects to verify all 450 nonblank added lines have cited ranges. |
| [`review/checks/combined.py`](checks/combined.py) | Uses local Git objects to check the bytes of the combined proposals. See [the reproduction steps](#reproduce-the-combination). |
| [`review/checks/counts.py`](checks/counts.py) | Recalculates S1, E4 and E5 under the stated assumptions. No device benchmarking. |
| [`review/checks/expected.py`](checks/expected.py) | Computes the T2 and T3 constants with the standard library. See [expected values](checks/README.md). |
| [`review/checks/lineage.py`](checks/lineage.md) | Regenerates the two baseline CSVs in memory. Restores the R1 signature digest and traces all five layers in its stateless row. |
| [`review/examples/check.py`](examples/README.md) | Replays 47 saved inputs with the same reference. Regeneration matched all 89,163 bytes of the saved file. |
| [`review/vectors/check.py`](vectors/README.md) | Checks seven signatures, field encodings, three hash controls and selected independent intermediate results. Regeneration matched the saved bytes. |
| [`review/vectors/roots.py`](vectors/roots.md) | Reconstructs roots for all seven fixed signatures without importing the reference or using secret fields. |
| [`review/vectors/depth.py`](vectors/depth.md) | Checks both depth-one public keys and the maximum balanced selector. It omits full maximum-depth generation. |
| [`review/vectors/controls.py`](vectors/controls.md) | Confirms two original rows and 12 expected rejections. A rejection alone cannot identify which check rejected a given input. |

## Limits

The table checker also ran against a disposable copy. It rejected ten separate changes. Six affected a comment, its recorded review ID, a proposed line range, a primary vote link, a remapped location and the base specification. Two changed a proposed line range or vote label in a saved draft description. Two changed the later MCP source mapping or its matching link. The unmodified copy passed before and after these checks. This tests consistency within the report. A reader still needs to assess whether the cited evidence supports a proposal.

The examples use public, synthetic test material. No production signing device, wallet crash, network transaction, side-channel measurement or fault experiment was involved. No result here certifies security, interoperability across implementations or complete test coverage. All published changes are unmerged review proposals. The [open decisions](decisions.md) describe what remains unresolved.
