# One positive example per documented function

[Coverage inventory](../coverage.md) · [Examples](examples.json) · [Replay and generation script](check.py) · [Supplemental vectors](../vectors/README.md)

The [draft’s vector requirement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3411-L3421) motivates this V1 sample, based on [FND-029674](https://shrincs.review/findings/FND-029674/). Each of the 47 `DOC` functions has one successful call with complete inputs and output. The same [Python reference](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py) produced and replayed these values. This establishes reproducibility only. Independent conformance, security, boundary coverage and V6 rejection cases [FND-028897](https://shrincs.review/findings/FND-028897/) remain separate questions.

## Read one example

Look up a function by name in [examples.json](examples.json). Each record gives its declaration, named inputs and output. For example, [`shrincs_sf_leaf_select`](examples.json#L988-L1002) takes structure bytes `0001` and counter 0. Its result is the ordered pair `[1, 254]`, meaning index one at height 254.

- `bytes_hex` contains two lowercase hexadecimal digits per byte, including leading zeros. Address objects also give the [address class and fields](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L256-L369). Their hex string is the complete 22-byte serialization. [`H_grind`](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L480-L495) consumes only the first ten address bytes.
- Integers, booleans and lists are JSON numbers, booleans and arrays. The `tuple` field holds an ordered result. A null input means `None`. Successful `Result` values appear directly. The [reference types](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L508-L544) give lengths and integer ranges.

## Follow the two paths

All key material is public test data. The seed is the first 48 bytes of SHA-512 over the ASCII text `SHRINCS DOC examples / public test data`. The message is `BIP 363 DOC example` and the context is `DOC`. All stateful signing steps describe a single use at counter zero on a depth-one UXMSS key.

| Example | What to compare |
| --- | --- |
| [Stateful signature](examples.json#L956-L1039) | The [WOTS+C mapping](examples.json#L490-L589) first reaches sum 240 at grinding count 20 [FND-014768](https://shrincs.review/findings/FND-014768/). The [FXMSS example](examples.json#L745-L802) adds one sibling. The complete signature is 548 bytes. |
| [Stateless component](examples.json#L880-L955) | The [component input](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1851-L1858) includes the stateful root. Test bytes `00` through `0f` supply optional randomness [FND-000154](https://shrincs.review/findings/FND-000154/). The inner signature is 5,776 bytes before the top-level indicator. |
| [FORS](examples.json#L803-L879) | Recovery gives `7a530e4a0297d869b8877474bf82549d`. Generation also compresses ten directly computed roots with [`T_k`](examples.json#L94-L116). Both calculations use reference helpers [FND-015244](https://shrincs.review/findings/FND-015244/). |
| [First hypertree layer](examples.json#L648-L744) | Tree 22,351,788,086 and leaf 76 use that FORS key as the WOTS-TW message. [Both checksum mappings](examples.json#L343-L432) end in digits `[0, 15, 10]`. The 704-byte XMSS signature starts the 3,520-byte hypertree signature. |

## Reproduce offline

Run from the root of the report branch. The [reviewed revision](https://github.com/Rob1Ham/shrincs-bip/tree/c0cccc61c02ab0973f7e33aa88db2a12091b5439) and this report use identical Python reference code. The script checks the reference file and its empty package initializer before import. It reads the specification and uses Python’s standard library.

```sh
python3.13 -B -I -S review/examples/check.py
python3.13 -B -I -S review/examples/check.py --generate | cmp - review/examples/examples.json
```

Replay reads the saved inputs and compares each result, declaration and serialized address. Generation constructs the inputs afresh, checks relationships between related calls and writes JSON to standard output. Both check the document’s function names and the expected SHA-256 of the complete JSON, including formatting. A local Python 3.13.5 replay took 19.16 seconds. Regeneration took 21.33 seconds and matched all 89,163 bytes. The example file’s SHA-256 is `4f12bd48c53e0461c194003b8f0c132865f598a17af9e4c6383cd7708c1030d7`.
