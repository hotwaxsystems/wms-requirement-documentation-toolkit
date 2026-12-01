# Evaluation notes

These notes record development checks, not a claim that every agent or installation has been tested.

## Discovery baseline

An independent agent received the conflict-and-approval scenario without the new skill. It correctly refused to label the result approved and retained the overage conflict. However, it wrote inferred controls as mandatory requirements, including "Unrecognized labels ... must be flagged ... before ... putaway", an explicit case-to-unit conversion, and pallet identifiers before putaway. It produced a full draft without first resolving the priority policy conflict.

The discovery skill therefore separates reported facts, confirmed target rules, suggestions and questions; requires one focused question for an unresolved decision; and explicitly prevents common controls from becoming requirements merely because they are plausible.

## Discovery with skill

The same scenario produced a review draft labeling the reported operation and target-confirmation gaps, kept the overage conflict explicit, did not assume FEFO or whole-pallet restrictions, and ended with one focused overage-policy question. All referenced discovery resources were readable. The writer was not yet present during this first check and was correctly reported as unavailable.

## Writing baseline and with-skill result

An independent agent without the writing skill kept the 5% policy unapproved and avoided selecting Kafka. However, it repeated the receiving behavior in a functional table, workflow and acceptance list, added an authorized-release control without a confirmed authority, and retained a Technical Design Considerations section in the business document.

With the writing skill, it created a 600-word Markdown review draft. It separated rules, process and checks; kept the 5% policy and expiry questions unresolved; omitted Kafka and schema proposals; and retained the known inspection handoff without inventing a release role or a detailed availability policy. Some questions grouped several related exceptions, which is acceptable in a document; live discovery still asks focused questions.

## Resume and domain-transfer check

A third independent evaluation preserved BR-001 while changing whole-pallet-only to permitted partial moves, recorded cumulative zero-overage as BR-002, removed resolved OQ-001, retained unanswered damage authority, and paused without restarting discovery. It identified disposition of excess physical goods as still undecided. In an unrelated spare-parts picking scenario it asked about order readiness without importing the previous receiving session or lot/expiry controls.

That evaluation found a minor routing ambiguity around saving handoffs versus creating business documents. The discovery entry point was clarified: discovery owns handoff updates; the writing skill owns business-facing requirements.

## Limits

These are initial behavioral evaluations in the available agent environment. They are not guarantees about every model or proof of Claude Code installation, cloud-document connectors, or all scenarios in the regression catalog. The resume/domain-transfer evaluation used only the skill and relevant raw inputs, not the expected-answer catalog. Package/link/frontmatter checks are recorded separately in the repository validation instructions.

## Source comparison refinement

Compared the discovery entry point with the source `grilling-with-docs` at the revision recorded in NOTICE. Added explicit reported-defect/verification distinctions, variable-policy maintenance/default probes, and affected-artifact tracking. See [the comparison](source-comparison.md) for retained and deliberately excluded behaviors.

In the post-refinement evaluation, the agent retained Site A zero and Site B 2% as distinct confirmed targets, described today's 5% as an unverified operator report identified as a defect by Purchasing, left Site C and the no-value/default outcome unanswered, distinguished supervisor maintenance from policy-decision authority, and listed receiving requirements/training as inaccessible follow-ups. It paused without further questions and did not claim to write files in a no-write evaluation. Static package and skill validation also passed.

## Domain clarification reference, version 0.2.1

The pre-change pallet/availability scenario already distinguished a wooden base, stock label, lot and eligibility meanings without imposing a one-to-one relationship or inspection policy. The new supporting reference makes this method explicit and extends it to identity scope, relationships, quantity scope, lifecycle and ownership; no additional user-facing skill was added.

A resume evaluation using the reference merged confirmed stock-group identity, permitted mixed products and Quality-controlled inspection eligibility. It removed answered OQ-001, narrowed OQ-002/OQ-003, retained unanswered split-label and lot-scope decisions, and paused. It did not infer mixed lots from mixed products, new labels on every split, or global label uniqueness. The evaluator reported no material reference gap. Package validation, eight validator tests and discovery skill validation passed.

## Current-software context and pain points, version 0.2.2

The baseline writing scenario already retained inspection/availability pain, a spreadsheet/telephone workaround and unmeasured impact. The refinement makes that behavior explicit in the writing entry point, supporting reference, template, review checks and discovery handoff, so vendor-facing context does not depend on the agent inferring it from a generic Business Need instruction.

A post-change run produced a 574-word document separating current process/software context, pain/gap and required improvement. It retained reported premature picking, manual coordination and reconciliation effort; connected them to pending-stock eligibility/visibility and Quality release checks; and kept frequency, hours lost, root cause and implementation approach unasserted. The saved document was inspected. Package validation, eight validator tests and writing skill validation passed.

## As-is, challenges, to-be and wishes, version 0.2.3

The pre-change store-order scenario already preserved four distinct views. The new reference, discovery instructions and both templates make that structure explicit and maintain it across the discovery-to-document boundary.

The discovery agent saved a 389-word handoff preserving email/Excel/printed picks as reported practice, missed orders as unmeasured pain, queue plus supervisor release as confirmed target, and AI/robotics as unassessed wishes. A separate writing agent used that actual handoff, not a reconstructed ideal brief, to save a 615-word vendor-facing document. Both saved artifacts were inspected. The document preserved BR/OQ IDs, current operating details and target controls; kept wishes outside agreed requirements; and did not invent an intake mechanism, ROI, later phase, or claim the queue resolves every cause. Both skill validations, package checks and eight validator tests passed.

## End-to-end consistency review, version 0.2.4

Two independent review passes checked workflow instructions and package/docs/examples. The core as-is/pain/to-be/wish-list flow, resume behavior and multi-workflow ID traceability were consistent. Four concrete refinements were made:

- Clarified that business work queues are valid requirements; only unselected technical mechanisms such as message queues are omitted. This resolves a wording ambiguity, not a previously demonstrated loss of a requirement.
- Added explicit reported as-is context to the shipped receiving requirements example, without inventing incident data.
- Made package validation reject broken or escaping declared skill paths.
- Made package validation detect Claude marketplace version drift and Codex inline/compatibility presentation drift.

The four new validator regression cases failed before implementation and passed afterward, bringing the suite to 12 tests. A writing probe retained the visible order work queue while leaving unselected Kafka messaging outside normative requirements. It also merged receiving and picking inputs with overlapping BR-001/AC-001 IDs using workflow-qualified references, without restarting discovery or marking unreviewed inventory excluded. Live host installation remains a separate check.

## One-area session guidance, version 0.2.5

Before the change, a receiving-to-picking probe immediately began picking discovery without suggesting a separate session; it did preserve receiving questions. The new session-focus reference and entry-point instruction recommend a new session for a genuine area switch, preserve the active handoff, and provide a starter while allowing relevant neighboring handoffs and user choice.

In the post-change probe, the picking switch produced a separate-session recommendation, receiving pause summary and focused starter before detailed picking questions. A receiving-to-putaway information question remained in scope. An explicit request to continue picking in the same chat was honored with separate area records and a focused picking question, without repeated insistence. No new chat, saved file or incentive formula was invented. Package checks, discovery validation and all 12 validator tests passed.

## Cycle-count draft audit, version 0.2.6

A separate user-requested Codex chat exercised discovery with seven fictional business answers, saved its handoff and drafted from it within a bounded discovery window. A subsequent audit found no lost confirmed business requirement, exclusion, wish or open question. One proposed check broadened "from worker start" to ambiguous "active" stock; start-time balance capture was buried in history wording, the explicit self-approval prohibition had no negative check, and capability content was mechanically retained among policy rules.

The writer now checks exact lifecycle boundaries and consequential recording/authority evidence, and can relocate capabilities without losing inherited IDs. A fresh writing evaluation used the actual saved handoff without reading the earlier draft. Its output retained worker-start restriction timing, selection-versus-start capture evidence, a proposed self-approval denial, unresolved late entry, and BR-007/009 traceability in capability sections. Both original and retest outputs were inspected. Skill/package validation and all 12 validator tests passed. This was a local-file skill test, not host plugin registration/installation.

## Receiving discovery-to-document test, version 0.2.6

A second user-requested Codex chat ran a receiving session with eight fictional business answers. Discovery ended after 2 minutes 50 seconds, before its ten-minute deadline, then saved/read its handoff and created the requirements draft from it. The initiating chat and a separate reviewer compared the artifacts with the supplied answers.

The draft preserved all 16 BR IDs and 10 active OQ IDs, resolved the obsolete 5% note only after an explicit business decision, compared cumulative accepted base units across changed packs (720 + 480 = 1,200), and distinguished delivered 120 from accepted 96/rejected 24. Rejected stock versus accepted inspection-held stock, Quality release versus placement, receipt retries/partial success, ERP reconciliation, serial exclusion, open lot/expiry applicability and unassessed wishes remained distinct. No concrete fidelity defect or further behavior change was indicated. Capability placement retained inherited IDs without forcing them into the policy section. This was local-file skill use, not installed-plugin discovery or live WMS acceptance execution.
