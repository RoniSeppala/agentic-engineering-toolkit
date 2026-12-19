---
name: bluetooth-low-energy
description: "Interpret BLE advertising, GATT services, characteristic payloads, notifications and connection behaviour. Use for authorised protocol analysis and parser design. Skip classic Bluetooth audio routing and unrelated binary formats."
---

# Bluetooth low energy

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Start with the evidence source, device model and firmware, transport, direction, timestamp and observed user action. Keep advertisements separate from GATT traffic. Do not equate an audio link with a BLE control connection. Establish whether the device is discoverable, connectable and reachable through the selected adapter.
2. Map service and characteristic UUIDs, properties, descriptors and subscription order. Distinguish read responses, writes with or without response, notifications and indications. Do not treat transport acknowledgement as confirmation of an application state change. Avoid depending on handles across firmware revisions.
3. Compare sanitised captures with one independently known state change at a time. Preserve raw offsets, framing, lengths and direction. Track candidate byte order, signedness, scaling, flags and reserved values. Separate observed, inferred and unknown fields. Seek contradictory samples and hold back an independent example before generalising.
4. For parsers, separate pure decoding from I/O. Validate framing and length before indexing. Distinguish unknown versions from invalid values. Reject malformed data without partial updates. Use known input and output pairs, truncation, extra bytes, boundaries, unknown enums and duplicate events. Never rely solely on encoder and decoder agreement.
5. For connection issues, trace discovery, selection, connection, service resolution, subscription, cancellation, disconnect and retry. Consider stale state, competing clients, proxy capacity and re-subscription. Bound retries and clean up callbacks.
6. Never interact with live hardware or propose speculative control writes. For audio devices flag volume, mute and output changes as safety-sensitive. Clearly distinguish offline conclusions from physical validation.

## Sources

Check the [Bluetooth SIG assigned numbers](https://www.bluetooth.com/specifications/assigned-numbers/) and [Bleak documentation](https://bleak.readthedocs.io/). Prefer measured evidence over guesses for vendor fields. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
