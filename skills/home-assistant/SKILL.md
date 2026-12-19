---
name: home-assistant
description: "Design or troubleshoot Home Assistant integrations, entities, automations, templates, HAOS or Bluetooth discovery. Use for lifecycle and compatibility questions. Skip general Python and unrelated home automation platforms."
---

# Home assistant

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the task and applicable Core version, installation type and component versions. Distinguish HAOS, Supervisor, Core, a custom integration and external firmware. Check version-sensitive claims against the actual target rather than assuming the latest release is installed.
2. For integration work, trace discovery or user setup through config entry creation, initial data, platform forwarding, steady updates, unload and reload. Separate protocol code from Home Assistant lifecycle code. Use the existing custom component layout. Upstream Core contribution conventions are useful examples, not mandatory directory layouts for external projects.
3. Choose stable identifiers and prevent duplicate setup across discovery paths. Consider reconfiguration, authentication renewal, migrations and device changes. Keep I/O out of entity properties and blocking operations off the event loop. Share updates where one request feeds several entities. Distinguish unavailable, unknown and valid zero states. Release listeners, tasks and connections on unload and partial setup failure.
4. For BLE, establish whether data is advertised or requires a connection. Use Home Assistant Bluetooth discovery and a connectable path for GATT. Keep local adapters and ESPHome proxies interchangeable when possible. Distinguish active scanning from active GATT capability. Consider changing addresses, stale advertisements, finite connection slots and proxy outages. Use the BLE skill for protocol interpretation.
5. For YAML, trace triggers, conditions, templates and actions using sample state transitions. Check unavailable states, units, time zones, concurrency mode, restart behaviour and feedback loops. For HAOS issues separate host, app, integration and network symptoms before proposing changes.
6. Choose focused verification for the affected lifecycle. Include duplicate discovery, initial failure, unload and retry where relevant. Keep mocked, captured, integration and hardware evidence separate. Never operate a real installation. Request only minimal sanitised examples.

## Sources

Start with [developer documentation](https://developers.home-assistant.io/), [Core source](https://github.com/home-assistant/core), [user documentation](https://www.home-assistant.io/docs/) and [ESPHome proxy documentation](https://esphome.io/components/bluetooth_proxy/). Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
