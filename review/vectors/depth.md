# V4 depth checks

[Report](../README.md) · [Coverage](../coverage.md) · [MCP records](../refresh.md#live-records)

[depth.py](depth.py) checks two complete public keys at depth one. At depth 32 it checks only the balanced selector, field conversions and size calculation. It generates no signature.

From the [fork at c0cccc6](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439), run `python3.13 -B -I -S review/vectors/depth.py`. The checker uses the standard library and the pinned reference package. A local Python 3.13.5 run took 2.47 seconds.

## Same seed at minimum depth

[FND-056284](../refresh.md#fnd-056284) was still in review during the later MCP check. The [six key generation inputs](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L26-L33) start at depth five. The [integration suite](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/integration/test_sign_verify.py#L75-L103) already checks that the two depth-one keys differ. These examples add fixed expected bytes.

Use the 48 consecutive public test bytes `00` through `2f`. Both shapes have two leaves at height 254. The [WOTS+C PRF address](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L342-L352) binds the shape. The [48-byte public key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1720-L1729) contains the seed’s final 16 bytes, the shared stateless root `017bd5a63a0ec4689a6e7ab02a58182b` and the stateful root below.

| Shape | Structure in hex | Stateful root in hex |
| --- | --- | --- |
| UXMSS | `0001` | `1bdea1fee29ab53b1d9f6448969a9750` |
| BXMSS | `0101` | `9ccf51e6f8a6b0737ce2721c8fb130ae` |

The checker independently hashes both leaves and the 512 leaves of the top XMSS tree, reducing adjacent pairs to each root. Both complete public keys matched the fixed bytes and the fork’s key generator.

## Current balanced maximum

[FND-055596](../refresh.md#fnd-055596) was accepted as informational for R4. Its depth 64, eight index bytes and 1,563 total bytes are historical. The [only balanced signing example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tools/gen_test_vectors.py#L104-L118) still uses depth five [FND-028430](https://shrincs.review/findings/FND-028430/).

At the [current limit of 32](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L104-L110), the [selector](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1764-L1783) returns height 223 for counters 0, 16,909,060 and 4,294,967,295. The [four-byte index encodings](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1876-L1880) are `00000000`, `01020304` and `ffffffff` [FND-001349](https://shrincs.review/findings/FND-001349/). The next counter selects no leaf. The calculated size is 1 + 16 + 4 + 2 + 512 + 32 × 16 = 1,047 bytes.

The [existing boundary tests](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/tests/unit/test_leaf_selection.py#L27-L49) already cover the endpoints. Computing a full [authentication path from scratch](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1818-L1823) would require 4,294,967,295 WOTS+C public keys. [REV-008580](../refresh.md#fnd-055596), [REV-008582](../refresh.md#fnd-055596) and [REV-008599](../refresh.md#fnd-055596) qualify that cost. A valid depth-32 signing row remains open.
