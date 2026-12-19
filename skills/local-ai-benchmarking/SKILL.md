---
name: local-ai-benchmarking
description: "Design or interpret LLM inference benchmarks, routing policies, quantisation, GPU sizing and cost comparisons. Skip ordinary AI-assisted coding and generic hardware questions."
---

# Local ai benchmarking

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Define a decision and success criteria first. Choose representative workloads, input lengths, modalities, output limits, concurrency and acceptable latency. Separate interactive from batch targets.
2. Record model revision, weights, quantisation, runtime, backend, device placement, context limit, KV cache format, sampling, reasoning settings and software versions. Track available memory after display, runtime, cache and other workloads. Treat advertised capacity and theoretical throughput as estimates.
3. Separate load, warm-up, prefill, time to first token, sustained generation and end-to-end task time. Distinguish cached and uncached inputs. Repeat trials and report sample count, dispersion, outliers, timeouts and failures. Avoid comparing tokens per second alone across tokenisers.
4. Score strict format, semantic correctness, tool use and successful completion separately. Keep held-out tasks and independent expected answers. For routing compare fallback frequency, retries, effective quality and privacy.
5. Compute cost per successful task with currency, date, utilisation, hardware assumptions and hosted charges. Show sensitivity to workload and resale assumptions. Identify what would change the recommendation. Use synthetic or sanitised examples and never contact private inference endpoints.

## Sources

Use release-specific model cards, runtime documentation and dated provider pricing. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
