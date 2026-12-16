# Decisions for wallet recovery, key import and signer faults

[Overview](README.md) · [Evidence index](evidence.md)

A wallet can recover a key and still lack trustworthy signing state. Count committed reservations, including those that produced no response. A read alone reserves no slot. Use the first table to decide what can happen after a restart and the second to identify what recovery establishes. The evidence links compare the fork at `c0cccc6` with the saved R4 review snapshot of 16 December 2026 UTC. Quoted passages are optional wording for discussion.

## Restart decisions

The [reservation rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3023) apply before any storage example. The [caller supplies the counter](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3417-L3421). Assume a checked key and let `n` be the slot the interrupted request intended to spend.

| Evidence available after restart | Decision for the next request | Basis |
| --- | --- | --- |
| The same protected store establishes the current next slot, with no unfinished reservation. | Serialize requests and persist the next advance or exhaustion before computing a stateful signature. | [Store then sign](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L36-L47) [FND-034277](https://shrincs.review/findings/FND-034277/) [REV-007032](https://shrincs.review/findings/FND-034277/#REV-007032) |
| The advance from `n` to `n + 1` was durably committed everywhere required. No signature was returned. | Leave `n` spent. If state remains trustworthy, start the next reservation at `n + 1`. | [No decrement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3003-L3007) [FND-028940](https://shrincs.review/findings/FND-028940/) [REV-005665](https://shrincs.review/findings/FND-028940/#REV-005665) |
| The final reservation durably recorded exhaustion, even if the response was lost. | Use `None` for subsequent calls. An authenticated exhaustion record takes precedence over counters. | [Last usable slot](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1825-L1830) and [replica rule](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L153-L156) [FND-005956](https://shrincs.review/findings/FND-005956/) |
| One configured store failed to commit or the result is uncertain. | Abort that attempt or use the stateless path. No stateful signing while the correct state remains uncertain. | [Every configured store](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L47) [FND-000030](https://shrincs.review/findings/FND-000030/) [FND-005955](https://shrincs.review/findings/FND-005955/) |
| The signer lost its trusted commitment, the host cannot open it, or only a static backup remains. | Use only the stateless path if signing. Do not restore a counter from that backup. | [Offloading disagreement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L158-L161) [FND-000010](https://shrincs.review/findings/FND-000010/) [FND-005942](https://shrincs.review/findings/FND-005942/) |

### S3 · Which replicas can establish current state?

**Keep the commit rule.** The [main instruction](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L47) and the [redundancy example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L161) now agree. [FND-000030](https://shrincs.review/findings/FND-000030/) is historical here. The unresolved point is when the [highest authentic counter](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L171-L175) represents current state under the [prohibition on restored counters](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3014). [FND-000010](https://shrincs.review/findings/FND-000010/) [REV-000734](https://shrincs.review/findings/FND-000010/#REV-000734) [FND-005956](https://shrincs.review/findings/FND-005956/)

**Decision.** Which record is trusted? What ties each update or exhaustion marker to this key? How does the wallet distinguish a partial update from a completed one? Narrow the claim about tolerating failed replicas unless the example answers all three. The alleged write sequence in [FND-029537](https://shrincs.review/findings/FND-029537/) remains under review and is disputed by [REV-007322](https://shrincs.review/findings/FND-029537/#REV-007322), [REV-007332](https://shrincs.review/findings/FND-029537/#REV-007332) and [REV-007340](https://shrincs.review/findings/FND-029537/#REV-007340). Leave journaling policy open.

> If remote copies are used, authentication alone does not establish which update completed most recently. When the signer cannot establish the current state for this key, only stateless signing remains available.

### S4 · What does the device know before reading the proof?

The [streaming example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L96-L109) checks the old root and calculates the next one. The [packing and sparse examples](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L112-L147) add a packet position and possibly references to empty subtrees. [FND-005942](https://shrincs.review/findings/FND-005942/) and its duplicate [FND-010856](https://shrincs.review/findings/FND-010856/) describe one question about what the device checks.

**Review the third-key example.** In the [four-key tree](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L59-L85), the third key belongs to the right pair and occupies its left slot. Changing 5 to 6 leaves its sibling at 1. Ask what fixes the path directions and level count before the host sends data, how the device distinguishes packets from internal nodes, and how it checks sparse reference heights. State the assumptions beside the example and leave the wire format open.

### S5 · When does the compression advice need a caveat?

The [compression example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L189-L196) can stand alone for trusted storage. If it also covers [remote replicas](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L163-L175), connect authentication to the bytes actually decoded. [FND-027799](https://shrincs.review/findings/FND-027799/) [REV-004599](https://shrincs.review/findings/FND-027799/#REV-004599) [REV-004603](https://shrincs.review/findings/FND-027799/#REV-004603)

> For compressed records from an untrusted store, authenticate the compressed record before decoding it and limit the decoded size to the wallet’s expected record size.

A separate privacy question concerns observable record lengths. [FND-020246](https://shrincs.review/findings/FND-020246/) and [FND-026995](https://shrincs.review/findings/FND-026995/) remain under review. [REV-007290](https://shrincs.review/findings/FND-020246/#REV-007290) and [REV-004402](https://shrincs.review/findings/FND-026995/#REV-004402) narrow what size alone establishes. Leave padding policy open unless the example promises to conceal changes in record size.

### S6 · What consumes a slot during transaction revision?

The [fresh address example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L177-L186) conditions its economic observation on no later receipts. Keep that conditional. [FND-013443](https://shrincs.review/findings/FND-013443/) raises the possibility of later deposits and [REV-001531](https://shrincs.review/findings/FND-013443/#REV-001531) disputes the stronger interpretation. Neither changes the reservation rule.

**Check two signing rounds for one input.** If the wallet signs both revisions statefully, it has used two slots even if only the second transaction is broadcast. Consider replacing the guide’s limited list of repeat-signing scenarios with this example. [FND-003257](https://shrincs.review/findings/FND-003257/) [REV-001037](https://shrincs.review/findings/FND-003257/#REV-001037)

## Key recovery and import decisions

| What the wallet has | What it can establish | What still needs evidence |
| --- | --- | --- |
| A 48-byte seed and the original supported shape and depth | [Key generation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1712-L1729) reconstructs both roots. Compare the result to the expected public key when available. | Stateful use still requires a trusted record of the next available slot. [FND-028562](https://shrincs.review/findings/FND-028562/) |
| The seed and original public key, without the original structure | The [public encoding](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2966-L2972) supplies the stateful root and a comparison target. | The wallet still needs to identify the structure to reproduce the key through `shrincs_keygen`. A wallet policy may already fix it. [REV-004764](https://shrincs.review/findings/FND-028562/#REV-004764) |
| A serialized 82-byte secret key | [Public-key extraction](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1731-L1741) reads stored fields. | [Import requires checking the entire generated key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2984-L2987). A matching extracted public key alone leaves that check outstanding. [FND-000256](https://shrincs.review/findings/FND-000256/) |
| A public key and a valid signature on one path | [Verification](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1889-L1894) checks the root for the selected component. | Any registration policy requiring evidence about the other component belongs to the consuming protocol. [FND-028537](https://shrincs.review/findings/FND-028537/) [REV-004722](https://shrincs.review/findings/FND-028537/#REV-004722) |

### K1 · Which signatures count together?

[Generation](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1720-L1728) uses the structure for `sf_root`. The stateless key material stays the same across structures under the same seed. The decision is how to name the unit of the [published budget](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L65-L68). [FND-000004](https://shrincs.review/findings/FND-000004/) [REV-000673](https://shrincs.review/findings/FND-000004/#REV-000673)

> When several FXMSS structures use the same seed, their SHRINCS public keys share the first 32 bytes. Count stateless signatures across those structures against the same stateless key’s budget.

This optional sentence is separate from the [key recovery draft](https://github.com/Rob1Ham/shrincs-bip/pull/5) and uses the existing budget. Leave wallet derivation design in [FND-000018](https://shrincs.review/findings/FND-000018/) separate from the [random seed requirement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1694-L1697). No derivation procedure follows from the recovery example.

### K2 · What does a key prefix mean?

**Keep the surrounding text.** The [key encoding](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2972-L2982) identifies the stateless component’s non-standard parameters. If readers use the image separately, qualify both the [public](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/shrincs-keys.svg#L33-L34) and [secret](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/shrincs-keys.svg#L83-L84) prefix labels with “SHRINCS parameters”. [FND-031484](https://shrincs.review/findings/FND-031484/) [REV-005882](https://shrincs.review/findings/FND-031484/#REV-005882)

The [seed list](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L493-L497) already calls `sk_prf` secret. Leave the consequence estimates in [FND-003993](https://shrincs.review/findings/FND-003993/) for separate analysis. Where another protocol is discussed, clarify that the prefix description defines the layout and makes no recommendation to reuse signing material across protocols. [FND-004209](https://shrincs.review/findings/FND-004209/) [Context handling](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2989-L2996)

### K3 · Is stateless-only use a key format or a signing choice?

A caller can [select the stateless path with `None`](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1758-L1760) for a normally generated key. The [constant-root suggestion](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L327-L331) needs a separate generation and import decision. The [generator](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1724-L1729) exposes no option to supply that constant. [FND-000256](https://shrincs.review/findings/FND-000256/) [FND-000407](https://shrincs.review/findings/FND-000407/)

> A signer that does not maintain state can use the stateless path with an ordinarily generated key. This choice leaves the public key unchanged.

Prefer this narrower explanation if the goal is wallet policy. It gives no public proof that the other path is disabled. Leave any such claim open pending a defined key form and analysis. [FND-000853](https://shrincs.review/findings/FND-000853/) remains under review with qualifications in [REV-000776](https://shrincs.review/findings/FND-000853/#REV-000776) and [REV-000808](https://shrincs.review/findings/FND-000853/#REV-000808).

### K4 · Can two signers reproduce a custom key?

[Verification ignores shape](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2236-L2238). The [reference signer](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1842-L1855) checks the shape before choosing either path. Keep those rules. Treat [custom shapes](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2307-L2331) as design guidance unless a reproducible generation and import procedure is selected. [FND-000561](https://shrincs.review/findings/FND-000561/) [FND-000256](https://shrincs.review/findings/FND-000256/)

**Check the same shape, depth and counter on two devices.** Which rule fixes the leaf order and who assigns the shape byte? If order may vary per key, identify how an importer recovers it. Otherwise keep one mapping per structure. [FND-003329](https://shrincs.review/findings/FND-003329/) and its duplicate [FND-027988](https://shrincs.review/findings/FND-027988/) cover this choice. Check that a proposed shape has leaves and a defined root before considering a selector. [FND-025022](https://shrincs.review/findings/FND-025022/) remains under review.

### K5 · Can a replacement signer identify a pruned key?

The [performance suggestions](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L148-L150) and [signing discussion](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L177-L178) lead to a [regeneration instruction](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L411-L416). Before retaining implementation advice, ask what identifies the strategy, what reproduces the root, and what prevents mixing ordinary and pruned keys during import. [FND-000132](https://shrincs.review/findings/FND-000132/) [REV-000019](https://shrincs.review/findings/FND-000132/#REV-000019) [FND-000256](https://shrincs.review/findings/FND-000256/)

> If pruning changes the generated root, a wallet needs a way to reproduce the same strategy throughout the key’s lifetime. The specified key generator has no pruning parameter.

Keep the optimization as a research topic if those answers are missing. The choice of retained leaves [FND-000331](https://shrincs.review/findings/FND-000331/) remains under review. Visibility of a strategy [FND-026570](https://shrincs.review/findings/FND-026570/) is a separate privacy consideration.

### K6 · Does the alternative randomizer still serve a purpose?

If K5 drops pruning advice, remove the related [substitution suggestion](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1254-L1255). Leave the [specified randomizer](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1105-L1125) unchanged. If the suggestion stays, first resolve the secret keying, all message and randomness inputs, and the output length of each sample. Naming an extendable-output function alone leaves those choices open. [FND-000825](https://shrincs.review/findings/FND-000825/) [FND-028775](https://shrincs.review/findings/FND-028775/) [REV-004750](https://shrincs.review/findings/FND-028775/#REV-004750)

### K7 · What must a registering party know?

Close this question for the [signature verifier](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1915-L1933). A protocol that registers keys can separately decide which paths a participant is expected to control. A stateful demonstration consumes a reservation and one example cannot establish how the whole tree was generated. [FND-028537](https://shrincs.review/findings/FND-028537/) [REV-004722](https://shrincs.review/findings/FND-028537/#REV-004722) [REV-004725](https://shrincs.review/findings/FND-028537/#REV-004725)

## Fault guidance

### F1 · Does the stateful result match the reservation?

The [persistence rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3015-L3023) govern allocation. The [verification inputs](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1900-L1911) omit the wallet’s reservation. Review two questions separately.

- **Allocation.** What independently connects the intended key and reserved slot to the leaf actually used? [FND-000505](https://shrincs.review/findings/FND-000505/) [FND-004383](https://shrincs.review/findings/FND-004383/)
- **Release.** Which invalid outputs could a final check catch, and what happens if the check fails? Treat [FND-002809](https://shrincs.review/findings/FND-002809/) and [FND-000841](https://shrincs.review/findings/FND-000841/) as one discussion. [REV-004534](https://shrincs.review/findings/FND-000841/#REV-004534) narrows the latter and [REV-004535](https://shrincs.review/findings/FND-000841/#REV-004535) records a duplicate vote.

> If a wallet checks a stateful signature before release, it still needs independent evidence that the selected leaf matches the reservation. A failed check does not undo a committed advance.

Keep the [fault-free determinism qualification](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1162-L1164). It grants no same-slot retry. [FND-028940](https://shrincs.review/findings/FND-028940/) [REV-005651](https://shrincs.review/findings/FND-028940/#REV-005651) [REV-005665](https://shrincs.review/findings/FND-028940/#REV-005665)

### F2 · Which stateless computations are checked independently?

Keep the [hardware-specific requirement and final verification caveat](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3382-L3389). Qualify its examples by asking what supplies the expected value and when the signer compares it. The [reference implementation is illustrative](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3417-L3421), so its behavior alone cannot establish what protection a deployed signer needs. [FND-034017](https://shrincs.review/findings/FND-034017/) [REV-006982](https://shrincs.review/findings/FND-034017/#REV-006982) [REV-006991](https://shrincs.review/findings/FND-034017/#REV-006991)

- **If a signer recovers roots from signatures**, identify an independent reference for the [FORS public key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1634-L1638) and each [intermediate root](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1156-L1164). Repeating a calculation on the same input has limited coverage. [FND-000842](https://shrincs.review/findings/FND-000842/) [REV-004539](https://shrincs.review/findings/FND-000842/#REV-004539) [REV-004540](https://shrincs.review/findings/FND-000842/#REV-004540)
- **If a signer computes roots separately**, ask which checks also cover the signature data, the values passed between stages and the final output. Cache suitability depends on available storage and how the expected values were established. [FND-001258](https://shrincs.review/findings/FND-001258/) [FND-001619](https://shrincs.review/findings/FND-001619/)

> A comparison checks the values presented to it. Its coverage depends on how independently those values were obtained and which faults the device is designed to detect.

Leave the existing warning about additional randomness intact. [FND-028698](https://shrincs.review/findings/FND-028698/) and [REV-004741](https://shrincs.review/findings/FND-028698/#REV-004741) qualify the example, while [FND-029865](https://shrincs.review/findings/FND-029865/) concerns faults that leave compared outputs unchanged. Neither supports a universal countermeasure.
