# Reproducing the proposed examples

[Review overview](../README.md) · [Evidence index](../evidence.md) · [CSV history](lineage.md) · [All checks](../validation.md)

Run the following from the report branch. These two scripts use only the Python standard library. Neither calls the reference functions under review, accesses the network or writes files. They use synthetic inputs. All estimates refer to [the reviewed fork](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439).

```sh
python3 -I -S review/checks/counts.py
python3 -I -S review/checks/expected.py
```

## Reading the arithmetic

| Question | Expected output and limits |
| --- | --- |
| [S1](../state-and-keys.md#s1) | Four positions plus exhaustion need 3 bits in a single field. All 256 positions plus exhaustion need 9. The packing rate of 32 still gives 27 hashes for 2³² keys. A 32-byte packet can hold 32 complete one-byte records if each wallet key is capped at 255 uses. See [FND-005913](https://shrincs.review/findings/FND-005913/), [FND-027864](https://shrincs.review/findings/FND-027864/) and [REV-004698](https://shrincs.review/findings/FND-027864/#REV-004698). |
| [E4](../claims-and-wording.md#e4) | At one compression per nanosecond, 521 compressions per leaf give about 115 million leaves per minute. Including the internal nodes, a depth-26 balanced tree fits, while depth 27 takes about 70 seconds. This model excludes the stateless root and non-hash overhead. Five reservations per second use 2²⁶ slots in about 155 days. See [FND-002461](https://shrincs.review/findings/FND-002461/), [REV-000940](https://shrincs.review/findings/FND-002461/#REV-000940) and [FND-000224](https://shrincs.review/findings/FND-000224/). |
| [E5](../claims-and-wording.md#e5) | For the [specified message and context](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L102-L107), verification bounds are 255–509 and 467–2,792 compressions. The upper-bound ratio is 5.49. Summing the layer bounds does not establish that a fixed signing key reaches both extremes. The UXMSS depth-255 average signing cost is 133,326 and generating the stateful tree costs 133,631. See [FND-000231](https://shrincs.review/findings/FND-000231/), [FND-015662](https://shrincs.review/findings/FND-015662/) and [FND-000221](https://shrincs.review/findings/FND-000221/). |

## Reading the fixed values

**[T2 · WOTS](../tests-and-tools.md#t2).** The hexadecimal WOTS-TW checksums are `104`, `1e0`, `000` and `190`. The final input separates checksum bits 5 and 7. For WOTS+C, the [grinding input](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L480-L497) gives digit sums 239, 240 and 241 at counters 28, 65,534 and 65,535. The middle result has digits `e5b57368f73f8eeee005c44a29664465`. These are direct checks of a map at chosen counters. They make no claim about the first valid counter. [FND-014768](https://shrincs.review/findings/FND-014768/) identifies the coverage gap. [FND-012191](https://shrincs.review/findings/FND-012191/) and [FND-004647](https://shrincs.review/findings/FND-004647/) inform the choice of inputs.

**[T3 · FORS](../tests-and-tools.md#t3).** The calculation constructs ten trees bottom up, independent of the [reference signing path](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1634-L1638). The first 130 digest bits select one leaf in each tree. Retain the selected preimage and thirteen siblings per path. Hashing the 2,240-byte signature gives `3afcc48ca4291af7e02b5f1c6dbd47b084c0034f416e4f569636216dda8a0bb9`. Compressing the ten roots in order gives public key `656caf9e76c3b900a64674e422ed82aa`. This checks one example. [FND-015244](https://shrincs.review/findings/FND-015244/) and [REV-001889](https://shrincs.review/findings/FND-015244/#REV-001889) explain why agreement between the signer and verifier alone leaves a gap.
