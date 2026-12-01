# Document structure

Scale the document to the actual need. Use the [template](../assets/requirements-document.md) as an outline, not a form whose headings must all be filled. Omit empty sections and instructions from the output.

## Default sequence

1. Descriptive title; identify a review draft if approval is not established.
2. Table of contents for a long pack, listing only actual sections. Skip for a short workflow document.
3. Executive Summary for a substantial pack: outcome, selected scope and consequential unresolved decisions. Do not invent ROI.
4. Business Need: problem/outcome, stakeholder context and upstream/downstream dependencies. Include supplied current processes, software context, pain points, gaps, workarounds and impacts following [current-state guidance](current-state-and-pain-points.md). Connect them to desired improvements without selecting the vendor's solution. Add scope boundaries only where they prevent misunderstanding.
5. Actors: people/teams performing or approving work, using confirmed business role names. Do not treat a workflow, module or the WMS as a human actor.
6. Core Business Rules: confirmed policy, definition, eligibility, limit or authority not already stated elsewhere. Use stable BR IDs and explicit applicability. Put rules before the process when it reduces repetition.
7. Business Process Story: activities in operating sequence, naming actor, trigger, action and outcome. Use stable BPS IDs for a multi-step formal document. An external system can perform an automated handoff when the responsibility is known.
8. Exceptions And Alternate Scenarios: only distinct departures from the main story. Use EC IDs. A prohibited event is an attempted exception, not a successful alternate flow.
9. Acceptance Examples: specific conditions, actions and observable outcomes, linked with a short Related line when useful. Use AC IDs; keep scenarios consistent with confirmed rules. Do not invent expected results for unresolved policies.
10. Supporting Requirements: only selected needs spanning workflows that cannot be expressed naturally above. Use REQ IDs and buyer-supplied targets. Avoid a second feature catalog duplicating process activities.
11. Out Of Scope: actual exclusions, deferred scope only when confirmed, and responsibility boundaries. Unreviewed topics do not belong here.
12. Open Questions: OQ IDs, unresolved choice/conflict, impact and known decision owner. A review draft can contain these; do not include blank sections or fabricated answers.

When the handoff contains substantive wishes, preserve them in Wish List For Evaluation before Open Questions. They remain distinct from confirmed to-be rules and actual exclusions; do not silently promote or discard them. The as-is process/challenges stay in Business Need, while the Business Process Story describes the confirmed target. If a target is still proposed, identify that status and its unresolved decisions.

For a full warehouse pack, use a concise overview plus one section/document per selected capability. Reuse cross-cutting definitions and policies instead of copying them into every capability. Keep IDs unique across the pack, using workflow prefixes when needed; preserve existing IDs rather than renumbering published references.

For inherited handoffs, preserve ID traceability without mechanically copying source categories. Group preparation, visibility or history capabilities where readers can find them, even if their inherited IDs start with BR. Keep true policies in Core Business Rules and link the process/checks to their single home.

## Business process diagram

Add a Level-0 business-flow summary only when it helps readers and sufficient facts exist. Show people, major actions, decisions and handoffs without schemas or technical components. Use an available renderer if requested; otherwise plain text or diagram source is acceptable, clearly labeled. Never link an image that was not generated. Do not require diagram tooling for document creation.

## Separate working context from the document

Evidence inventories, technical ideas, session history and tool instructions belong in the handoff. Business readers need the agreed process and open decisions, not a narrative of the agent's research. Respect explicitly requested source attribution; do not fabricate it or remove requested traceability.
