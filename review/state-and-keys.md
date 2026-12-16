# State management and key handling

[Overview](README.md) · [Decisions](decisions.md) · [Cited changes](changes.md) · [Evidence](evidence.md)

Start with the storage arithmetic in S1. The recovery question in K1 can proceed independently. For the other decisions, distinguish what the signing algorithm accepts from what a wallet must remember.

## S1

**How many states must the wallet store?**

Count each usable slot and one exhausted state. The [four-slot example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L186-L187) needs five states, or three bits in one field. The [UXMSS example at depth 255](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L18-L19) needs 257 states, or nine bits, unless the wallet records exhaustion separately [FND-005913](https://shrincs.review/findings/FND-005913/). In the [packing example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L112-L127), 32 nine-bit fields occupy 36 bytes before overhead. State the assumed width. [FND-027864](https://shrincs.review/findings/FND-027864/) concerns the example only, as [REV-004698](https://shrincs.review/findings/FND-027864/#REV-004698) explains. Check that a restart after the last reservation cannot restore a usable slot.

## S2

**When is a slot spent?**

The [signer rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3003-L3023) already prohibit concurrent signing. [FND-034277](https://shrincs.review/findings/FND-034277/) concerns the [guide](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L36-L47), a distinction stressed by [REV-007032](https://shrincs.review/findings/FND-034277/#REV-007032). Trace two overlapping requests for one key. Only one can reserve a given slot. A failed write calls for aborting or switching to stateless signing. A durable reservation followed by a crash consumes the slot even if no signature reached the caller. Keep the retry concern in [FND-028940](https://shrincs.review/findings/FND-028940/) separate from write failure.

## S3

**Which copies can establish the current state?**

Read the [backup and export rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L3012-L3025) alongside [storage guidance](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L27-L34). [FND-000010](https://shrincs.review/findings/FND-000010/) asks where live replication ends and restoration from backup begins. The [commit rule](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L47) already covers all configured media, addressing the earlier wording in [FND-000030](https://shrincs.review/findings/FND-000030/).

For [replicated records](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L149-L175), ask how authentication binds the key, counter and exhaustion status [FND-005956](https://shrincs.review/findings/FND-005956/). Apply S2 to a partial write, a stale copy and loss of the trusted device. If the signer cannot establish current state, the stateless fallback applies.

## S4

**What does a Merkle opening establish for this key?**

Under S3, the [offloading example](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L49-L109) needs a trusted link between the chosen key and its position. Check how the device determines the expected path length and distinguishes leaf data from internal hashes [FND-005942](https://shrincs.review/findings/FND-005942/). Preserve streaming one sibling at a time. If the proof fails to open the stored root, the device cannot use the host's counter for stateful signing. The highest-counter rule concerns independent replicas.

## S5

**When does compressed state cross a trust boundary?**

Determine whether [remote storage](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L163-L175) and [compression](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L189-L196) apply to the same record. [FND-027799](https://shrincs.review/findings/FND-027799/) concerns untrusted compressed input, as [REV-004599](https://shrincs.review/findings/FND-027799/#REV-004599) and [REV-004603](https://shrincs.review/findings/FND-027799/#REV-004603) explain. If a remote host supplies compressed state, check that the receiver authenticates the compressed bytes before decoding and limits the decoded size. If decoding only handles trusted local data, close this concern for that workflow.

## S6

**What does a fresh address guarantee?**

The [guide](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/docs/state.md#L177-L187) conditions its economic assessment on the absence of later deposits. [REV-001531](https://shrincs.review/findings/FND-013443/#REV-001531) disputes the reading in [FND-013443](https://shrincs.review/findings/FND-013443/). Keep the existing wording if readers can tell that address freshness never permits counter reuse. Separately, walk through two rounds of a changing transaction [FND-003257](https://shrincs.review/findings/FND-003257/). Each new stateful signature consumes a reservation under S2, even for one address. This leaves S1's storage calculation unchanged.

## K1

**Which inputs recover a key and which keys share a budget?**

Read the [recovery claim](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L308-L316) against the [key inputs](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2959-L2965) and [key generator](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1713-L1729). Recreating the original pair requires the original shape and depth or a policy that reproduces them [FND-028562](https://shrincs.review/findings/FND-028562/). A known public key supplies the stateful root, as [REV-004764](https://shrincs.review/findings/FND-028562/#REV-004764) notes. It does not recover the counter. S3 still applies.

Compare two shapes using one seed. Both derive the same stateless key. The [overview](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L65-L68) and [budget rationale](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L194-L195) should make clear that the two shapes share one budget [FND-000004](https://shrincs.review/findings/FND-000004/). Ask whether the [seed requirements](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L489-L497) adequately distinguish independent keys from that example [FND-000018](https://shrincs.review/findings/FND-000018/).

## K2

**What can a reader infer from the key layout?**

Compare the [public](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/shrincs-keys.svg#L33-L34) and [secret](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/img/shrincs-keys.svg#L83-L84) labels with the [parameter qualification](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2972-L2982). [FND-031484](https://shrincs.review/findings/FND-031484/) and [REV-005882](https://shrincs.review/findings/FND-031484/#REV-005882) support a narrow check of whether the figure identifies the nonstandard parameters. Treat reuse of those prefixes in another protocol as a separate question [FND-004209](https://shrincs.review/findings/FND-004209/). For [secret handling](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L495-L497), check whether readers understand that both `sk_seed` and `sk_prf` require protection [FND-003993](https://shrincs.review/findings/FND-003993/).

## K3

**Can a disabled component pass the import check?**

The [constant-root suggestion](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L331) must be read with the [requirement to reproduce the signing key](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2984-L2987). [FND-000407](https://shrincs.review/findings/FND-000407/) covers the disabled component and [FND-000256](https://shrincs.review/findings/FND-000256/) the broader consistency question. Trace the same key through generation, backup and import. If ordinary key generation cannot reproduce it, distinguish the suggestion from supported key forms. Keep the equality check intact when evaluating K4 and K5.

## K4

**Which custom shapes can a signer use?**

Compare [shape handling](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2236-L2238) with the [signer's input checks](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L1842-L1848). A verifier can be independent of tree shape even when a signer rejects reserved identifiers [FND-000561](https://shrincs.review/findings/FND-000561/). Apply K3 to any claimed support for custom keys [FND-000256](https://shrincs.review/findings/FND-000256/). Separately, ask how the [leaf selection rule](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2303-L2331) can vary by key if its only inputs are shape, depth and counter [FND-003329](https://shrincs.review/findings/FND-003329/).

## K5

**Can a pruned key be recovered consistently?**

Before relying on the [hardware wallet advice](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L411-L416), ask how a wallet keeps pruned and ordinary keys separate [FND-000132](https://shrincs.review/findings/FND-000132/) and reproduces a pruned key under the [import requirement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2984-L2987) in K3 [FND-000256](https://shrincs.review/findings/FND-000256/). If either answer is unclear, treat pruning as a research option. Even with reproducible import, assess whether signatures reveal the pruning policy [FND-026570](https://shrincs.review/findings/FND-026570/).

## K6

**Does the optional randomizer advice still belong?**

If K5 drops pruning advice, check whether the [optional replacement](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L1254-L1255) has any independent purpose. If the option remains, compare its stated inputs with [`PRF_msg_sl`](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/impl/shrincs.py#L563-L570). [FND-000825](https://shrincs.review/findings/FND-000825/) concerns preserving every input, including the message. [FND-028775](https://shrincs.review/findings/FND-028775/) separately asks how the replacement is keyed and how outputs are sized. Naming a function alone leaves both questions open.

## K7

**Who decides what key registration must prove?**

The [key representation and import rules](https://github.com/Rob1Ham/shrincs-bip/blob/c0cccc61c02ab0973f7e33aa88db2a12091b5439/SHRINCS.md#L2957-L2987) describe the signer's key material. [FND-028537](https://shrincs.review/findings/FND-028537/) asks what another party can establish about both roots when registering a public key. Identify the consuming protocol and the assurance it requires. If only that protocol needs a registration policy, close the question here without changing signature verification.
