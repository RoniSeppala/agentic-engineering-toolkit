---
name: architecture-review
description: "Evaluate system boundaries, architectural alternatives or consequential refactors. Use for design decisions and architecture reviews. Skip ordinary implementation and local cleanup."
---

# Architecture review

Apply the relevant steps only. Work from authorised artefacts and sanitised evidence. Never contact live infrastructure, even for reads. In a shell-disabled session, reason from supplied material and provide manual checks. Do not delegate execution or activate an advisor.

1. Identify the decision, constraints, change horizon and undesirable outcome. If the request is exploratory, mark working assumptions. Keep the existing design as a candidate.
2. Follow one representative request through the system. Mark who owns state, where transactions end, which calls cross trust or failure boundaries and what happens if a dependency times out after committing.
3. Compare the smallest viable change and one credible alternative against the same criteria. Include operating effort, data migration, testability and reversibility. Require a concrete benefit before adding another service, queue or abstraction.
4. Stress the leading option with retries, concurrent writers, partial rollout and rollback where applicable. Name a measurable signal that would expose a bad decision.
5. Lead with a recommendation and the evidence that could reverse it. When a record is requested, capture context, decision, rejected options, consequences and a safe migration checkpoint. Avoid imposing a document on a small question.

## Sources

Prefer project decisions and upstream contracts for the actual dependencies. Look up version-sensitive details only when they affect the answer. Use public identifiers in queries and distinguish documented behaviour from observations.
