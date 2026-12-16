# Reconstructing the seven public roots

[Vector overview](README.md) · [Fixed examples](fixtures.json) · [Python check](roots.py)

All six stateful paths and the single stateless path reached their expected roots on Python 3.13.5. Run the check from the report branch root.

```sh
python3.13 -B -I -S review/vectors/roots.py
```

The script checks the file’s SHA-256 before parsing it and each signature’s SHA-256 before reconstructing any root. The pinned file digest is `f79a67488a57adddf0859154ea7a5ab687a3fe6a0f0ee1084552338f01e4036c`. Only the Python standard library is imported. The equations and [parameters](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L99-L108) follow the fork at `c0cccc61c02ab0973f7e33aa88db2a12091b5439`.

The inputs to reconstruction are the public key, context, message and signature. The counter labels identify the rows. The [public key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1915-L1933) supplies the public seed and both roots. Both roots enter the message hash, and the final node must equal the root for the selected path. This checks consistency with the supplied public key. The script ignores private fields and precomputed intermediate values.

## V4 · Stateful paths

The [wire format](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1941-L1968) gives one, two or three index bytes in these rows. The [hash address](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L267-L282) uses eight. The script checks the stored grinding counter against the constant sum, completes the [32 WOTS+C chains](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L983-L997) and combines the siblings in [authentication path order](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1348-L1368).

| Key | Counters | Siblings per path | Reconstructed stateful root | Coverage |
| --- | --- | ---: | --- | --- |
| BXMSS-8 | 0, 255 | 8 | `2b4ee2f0c2c914e940c01de317aef9ca` | First and last leaves [FND-028430](https://shrincs.review/findings/FND-028430/) |
| BXMSS-9 | 511 | 9 | `d578eadb8741d5c73c1676ea64ebbbee` | Two-byte index above 255 [FND-002164](https://shrincs.review/findings/FND-002164/) [FND-001349](https://shrincs.review/findings/FND-001349/) |
| UXMSS-17 | 8, 16, 17 | 9, 17, 17 | `2073bd9d6167dcdfe53dee6b1a660498` | Last two leaves and grinding counts 255 and 256 [FND-001971](https://shrincs.review/findings/FND-001971/) [FND-004473](https://shrincs.review/findings/FND-004473/) [FND-014608](https://shrincs.review/findings/FND-014608/) |

The rows leave four-byte middle positions in [FND-013718](https://shrincs.review/findings/FND-013718/) open. The stateless row is labeled with the first unavailable UXMSS counter [FND-014268](https://shrincs.review/findings/FND-014268/). The check reads the signature indicator directly, so it does not exercise the signer’s counter selection.

## V5 and P4 · Stateless path

The UXMSS-17 row labeled 18 binds context `0080ff` to the message [FND-000154](https://shrincs.review/findings/FND-000154/) [FND-031319](https://shrincs.review/findings/FND-031319/). The script uses the randomizer in the signature. Tests of optional randomness and HMAC padding remain in the [vector overview](README.md#v5) [FND-002790](https://shrincs.review/findings/FND-002790/).

The [digest split](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1577-L1588) yields 36 tree bits and nine leaf bits [FND-031212](https://shrincs.review/findings/FND-031212/). The script recovers the [FORS public key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1528-L1552) from ten paths, then computes three [checksum digits](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L699-L706) for each set of 32 message digits [FND-004647](https://shrincs.review/findings/FND-004647/). These five instances leave exhaustive checksum coverage [FND-006014](https://shrincs.review/findings/FND-006014/) open.

For [FND-030083](https://shrincs.review/findings/FND-030083/), reading nine bits at a time from the combined 45-bit path gives this [bottom-up traversal](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1192-L1201). Each [XMSS root](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1112-L1125) becomes the next layer’s message.

| Layer | Tree | Leaf | Reconstructed XMSS root |
| ---: | ---: | ---: | --- |
| 0 | 59793994561 | 499 | `61f177eff31552ad8899f47a35b8fbcc` |
| 1 | 116785145 | 321 | `b7f130311d656b0696af0bed564cb1c3` |
| 2 | 228095 | 505 | `b58b83d4be75350f690b8d425157a549` |
| 3 | 445 | 255 | `fdefdc615f5d7576b3db33e7a86941cf` |
| 4 | 0 | 445 | `29be144f0cde1124db893390f0610796` |

Only the last root is compared with the public key. The intermediate values are reproducible checkpoints for this one path. [REV-004997](https://shrincs.review/findings/FND-030083/#REV-004997), [REV-004999](https://shrincs.review/findings/FND-030083/#REV-004999) and [REV-005001](https://shrincs.review/findings/FND-030083/#REV-005001) narrow P4 to compatibility guidance. Key generation, signing, rejection behavior and general interoperability remain outside this fixed check.
