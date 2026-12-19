---
name: embedded-development
description: "Review microcontroller firmware, peripherals, ESPHome, ESP-IDF, Arduino, Zephyr, interrupts and real-time state machines. Skip ordinary host code and simple use of an existing proxy."
---

# Embedded development

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Establish exact board, MCU variant, framework release, clock, pin mapping and electrical constraints. Check boot straps, shared pins, voltage levels and safe startup outputs against the matching schematic and datasheet. Mark missing information.
2. Trace inputs, state transitions, timers, outputs and recovery. Use monotonic time and wrap-safe elapsed comparisons. Distinguish interrupt, scheduler and task contexts. Keep interrupt work bounded and review shared-state ownership, atomicity and queue overflow.
3. Budget stack, heap, static allocations, timing, power and peripheral contention. Consider watchdog, brownout, storage wear and partial updates. For wireless firmware account for coexistence and limited buffers.
4. Prefer the highest-level supported configuration that meets the requirement. Separate deterministic logic from device access. Test simulated bounce, timer rollover, reset, invalid states, timeouts and lost events.
5. Describe hardware verification and recovery for the owner. Never flash, actuate or contact a device. Separate compilation and simulation from physical results.

## Sources

Check the board datasheet, [Espressif](https://docs.espressif.com/), [ESPHome](https://esphome.io/) or [Zephyr](https://docs.zephyrproject.org/) documentation. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
