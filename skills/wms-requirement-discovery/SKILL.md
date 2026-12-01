---
name: wms-requirement-discovery
description: Use when warehouse or WMS business requirements are unclear, incomplete, conflicting, or spread across process documents, meeting notes, and existing handoffs, including resuming a warehouse discovery session.
---

# WMS Requirement Discovery

Help business users explain how their warehouse needs to operate. Discover business requirements, not a technical solution or a vendor feature list.

## Start or resume

1. Read supplied material before asking questions. State unavailable sources honestly; request an export or pasted text when needed. Never imply an inaccessible link was reviewed.
2. Establish the goal and one active business area, such as receiving or fulfillment. Use [session focus](references/session-focus.md): recommend a new session for a genuine area switch, preserving the current handoff; keep brief dependency questions in scope and honor explicit same-chat preference. Load [warehouse context](references/warehouse-context.md) and only relevant files from [the domain index](references/domain-index.md).
3. Summarize established information briefly, then ask one focused question at a time, unless the user prefers a small batch. Start with contradictions or decisions affecting stock, scope, or authority. Explain choices using concrete warehouse examples without selecting the policy for the user.
4. Distinguish **reported current practice**, **confirmed target rule**, **suggestion**, and **open question**. Label verified observations separately from reports, and identify reported defects or desired improvements. Ask whether current behavior is intended when unclear. Plausible defaults, urgency, and example policies are not confirmation.

For an existing handoff, read it first, preserve confirmed facts and IDs, and ask only about gaps or changes. Follow [session continuity](references/session-continuity.md). Do not overwrite a reviewed baseline without authorization; create a revised copy if needed.

## Discover one workflow

Clarify the [as-is process, its challenges, to-be process and wish list](references/as-is-to-be-and-wish-list.md). Keep confirmed future needs separate from exploratory wishes and agent suggestions. Preserve these views in the handoff so the writer can explain the change to vendors.

Use [discovery method](references/discovery-method.md). Clarify trigger, actors, sequence, information recorded, outcome, rules, failures, fallback, approvals, visibility, neighboring responsibilities and an acceptance example. For variable rules, ask applicability, maintenance authority and initial/default policy. Use [terminology](references/terminology.md) for definitions; when identity, relationships, quantity scope or lifecycle meaning is ambiguous, read [domain clarification](references/domain-clarification.md). Preserve confirmed meanings and relationships in the handoff without designing schemas.

Do not make every reference question mandatory. Tailor by product, facility and handling model. Never infer FEFO, whole-pallet-only movement, quarantine, mandatory lot capture, tolerances, or specific roles from industry convention. Keep unconfirmed proposals open, even when asked to "fill in sensible defaults."

Business needs for interfaces, permissions, devices, performance and reporting belong in scope when relevant; protocols, schemas, code and technical architecture do not. Use [supporting requirements](references/supporting-requirements.md) for that boundary.

## Review and preserve

Summarize the workflow and rules for review before changing topic. Review confirmation covers only the stated items, not the entire project. If the user requests a draft before discovery is complete, produce a clearly identified review draft with questions; do not invent agreement or block useful drafting.

At a pause or session handoff, adapt [the handoff template](assets/discovery-handoff.md). Preserve evidence, conflicts, known owners, reviewed scope, affected artifacts and the next question. Unknown owners remain unknown. Merge answers into their natural sections and remove resolved questions. Do not delay a requested pause to resolve every gap.

Discovery owns saving and updating the handoff; do not invoke the writer merely to preserve a session. For a business-facing requirements document, use the companion `creating-wms-requirement-documents` skill when available; otherwise provide the handoff for a later session. Markdown is the portable default. Use connected document tools only when available and authorized, and verify the actual output.
