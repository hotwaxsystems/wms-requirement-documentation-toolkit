---
name: creating-wms-requirement-documents
description: Use when drafting, reviewing, or revising business-facing warehouse or WMS requirements from discovery handoffs, process notes, existing documents, or sufficiently complete source material.
---

# Creating WMS Requirement Documents

Write what the warehouse business needs and why, with clear processes, rules and examples. Produce a reviewable document, not a proposed implementation or a vendor capability claim.

## Ground the document

Read the supplied material and existing document before drafting or editing. Use a requirements handoff when provided; do not force users through discovery again when the material is sufficient. State unavailable inputs rather than pretend to read them.

Separate current practice, confirmed target behavior, proposals and unresolved questions. Do not infer approval, roles, tolerances, dates, volumes, expiry policy, security thresholds or product availability. When important details are missing, ask focused questions or produce the requested review draft with explicit Open Questions. Do not refuse all drafting because some policies remain undecided.

Read [document structure](references/document-structure.md), [writing and review](references/writing-and-review.md), and the [document template](assets/requirements-document.md). For warehouse interpretation or coverage gaps, selectively use the shared [domain index](../wms-requirement-discovery/references/domain-index.md); those guides suggest questions, not requirements. Both skill directories ship together in this toolkit.

## Draft or revise

1. State business outcome, scope and stakeholders. Carry the handoff's as-is process, challenges, gaps, workarounds and impacts into the document using [current-state guidance](references/current-state-and-pain-points.md). Distinguish confirmed to-be requirements from wish-list items for evaluation. Connect pain to required improvements without invented causes or metrics. Distinguish sponsors, actors and downstream consumers.
2. Write confirmed policies once in Core Business Rules. Describe actor-led work in Business Process Story, referencing a rule when useful instead of restating it as another requirement.
3. Add distinct exceptions and measurable acceptance examples. Preserve exact rule scope and start/release events; check consequential timing and explicit authority prohibitions, not only successful actions. Distinguish recording information from displaying it. Label unagreed checks as proposed.
4. Include business requirements for handoffs, access, devices, reporting, performance or delivery rights when selected. Preserve supplied technical constraints as constraints. Omit unselected technical proposals such as message queues, database tables and API mechanisms; retain them in working context if needed. A business work queue, such as orders awaiting release, is a valid requirement, not a messaging design.
5. Use Open Questions for unresolved choices or conflicting evidence. State who must decide only when known. Do not bury a proposed policy in normative prose and qualify it only afterward.

Keep IDs traceable; inherited IDs do not dictate section placement or justify copying capabilities into policy rules. When an answer changes, update its rule, process, example and scope; remove resolved questions. Preserve unrelated text. Report inaccessible dependents as follow-ups, not completed updates.

## Deliver and verify

Use the requested format and location. Markdown is the connector-free default; use a document tool only when available and authorized. Never claim a Google Doc, diagram, link, approval or update that was not actually created or verified. Diagrams are optional; a plain business process remains usable without a rendering tool.

Check contradictions, duplication, scope, quantities/units, product/site applicability, unresolved decisions and traceability to supplied facts. Verify that supplied current-state challenges remain visible and connect to required outcomes and acceptance examples. Describe the result as a review draft unless approval is explicitly established. State remaining business decisions concisely outside the document as well.

When discovery is needed, offer the companion `wms-requirement-discovery` skill or ask the missing question directly. No other plugin is required.
