# Why the signature CSV fingerprint changed

[Lineage script](lineage.py) · [Coverage inventory](../coverage.md) · [Supplemental vectors](../vectors/README.md)

**Two index fields account for the entire fingerprint difference.** The [deep examples](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L136-L167) use leaf depths 65 and 255. The [current 32-bit limit](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L104-L110) makes both [serialized indexes](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1876-L1880) four bytes wide. Restoring four leading zero bytes to each in memory reproduces the R1 fingerprint [FND-001349](https://shrincs.review/findings/FND-001349/).

| Positive signature CSV | SHA-256 |
| --- | --- |
| [Reviewed fork](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/vectors/signatures_valid.csv.fp#L1) | `7db1e21015b7bba6b8b70dc9e547038472ef9c86644086ffaf93d5c8154cd279` |
| R1 at `PIN-R1-bip-vectors` | `d63891b6bbc7076b8e7b2b7e8c8e6a8ed346d45f1b2f77c2d37f49a9e21c364a` |

## Reproduce offline

Run from the report branch root. Its source and generator match the fork at `c0cccc61c02ab0973f7e33aa88db2a12091b5439`.

```sh
python3.13 -B -I -S review/checks/lineage.py
```

The script checks the pinned source hashes and rebuilds both CSVs in memory using the fork’s public test inputs and reference functions. With `--saved` it reads existing CSVs in `vectors/` using only the standard library. Both modes check fixed SHA-256 values before tracing the rows. Neither rewrites fixtures or fingerprints [FND-028964](https://shrincs.review/findings/FND-028964/) [FND-029089](https://shrincs.review/findings/FND-029089/). Local Python 3.13.5 runs gave identical output in 13.84 seconds and 0.03 seconds respectively.

- Matching serialized test keys to the [key generation table](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L26-L53) leaves [rows 1, 2 and 4](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L71-L134) unmatched. The dash in the output means a missing table entry [FND-002517](https://shrincs.review/findings/FND-002517/#REV-000882).
- The last depth-255 example still uses counter 254 [FND-001971](https://shrincs.review/findings/FND-001971/). The five grinding counts are 30, 69, 9, 73 and 65. Each high byte is zero [FND-004473](https://shrincs.review/findings/FND-004473/). All rows still use the five-byte message `hello` and an empty context [FND-002790](https://shrincs.review/findings/FND-002790/).

## The unchanged stateless row

Using row 4 alone, the script recomputes the [digest split](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1578-L1588), [FORS key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1528-L1552) and [five-layer walk](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1195-L1201) with SHA-256 and big-endian addresses. The recovered public root matches. The initial tree bytes `8c36ec822e` have bits 36–38 clear. Leaf bytes `0614` give 20 after masking [FND-031212](https://shrincs.review/findings/FND-031212/). The layer walk is already specified [FND-030083](https://shrincs.review/findings/FND-030083/#REV-004997).

| Layer | Tree in hex | Leaf | WOTS-TW checksum |
| ---: | --- | ---: | ---: |
| 0 | `c36ec822e` | 20 | 275 |
| 1 | `61b7641` | 46 | 230 |
| 2 | `30dbb` | 65 | 321 |
| 3 | `186` | 443 | 236 |
| 4 | `0` | 390 | 235 |

Bits 5 and 7 agree in every [checksum](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L699-L706) [FND-004647](https://shrincs.review/findings/FND-004647/). Across the five WOTS-TW messages, 68 byte values appear. Among them, 285 pairs contribute unequal amounts to the checksum but have identical counts in each layer [FND-006014](https://shrincs.review/findings/FND-006014/). These observations describe one stateless signature. They establish no general conformance result.
