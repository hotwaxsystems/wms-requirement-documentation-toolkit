# Comparison with the source discovery skill

Compared with [grilling-with-docs](https://github.com/hotwaxsystems/delivery-team-skills/blob/1d3274327a178d5000867ccaada889fe1b0eab38/discovery-to-design-toolkit/skills/grilling-with-docs/SKILL.md).

This is a focused adaptation, not a verbatim copy. The source supports requirements, solution design, implementation planning and general discovery; this package handles warehouse business requirements only.

| Source behavior | WMS adaptation |
| --- | --- |
| Read supplied evidence before detailed questions | Retained, with explicit handling of inaccessible links and evidence strength. |
| Clarify mode before following a track | Establish goal and scope, but do not ask users to select solution design when they already requested WMS requirements. |
| Focused one-question discovery | Retained; user preference may explicitly allow a small batch. |
| Clarify domain terms and actors | Retained in warehouse context, terminology and workflow guides. |
| Separate requirement, design, as-built, defect/improvement and open information | Business handoffs distinguish reported/verified current facts, intended behavior, reported defects, target decisions, proposals and questions. Mechanisms stay out of the business requirement. |
| Probe applicability, triggers, failures, defaults, configuration and neighbors | Retained, with explicit business-level policy scope, maintenance authority, initial/default rule and effective timing. No automatic conservative default is selected. |
| Enrich handoffs and remove resolved questions | Retained; preserve IDs and reviewed baselines, merge answers into their natural home. |
| Propagate changed decisions | Explicit affected-artifacts list, with update status and inaccessible follow-ups. |
| End-of-session handoff check | Evidence, intent, applicability, fallback, terminology, neighbors, conflicts and dependents checked without blocking a requested pause. |
| Design/implementation research tracks | Deliberately excluded; business interface and control outcomes remain in scope. |

The source's multi-mode tags are adapted as evidence and intent distinctions rather than rigid mutually exclusive categories: a reported current behavior can also be a reported defect. Domain examples remain choices until the buyer confirms them.

## Evaluation

Before the explicit refinements, the source-parity scenario already produced site-specific target rules, a reported defect, unresolved Site C policy and inaccessible-document follow-ups. It did not explicitly distinguish the initial/no-value policy as a separate decision. The refinements make these checks discoverable in the entry point and handoff template, rather than depending on the agent inferring them from broader instructions. Re-run results belong in evaluation notes; do not interpret this comparison as proof of universal behavioral equivalence.
