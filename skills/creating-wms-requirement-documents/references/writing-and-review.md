# Writing and review

## Clear business language

Use active voice and the organization's terminology. Define abbreviations on first use. Prefer readable paragraphs and short lists; use tables for real comparisons, ownership or tracking rather than forcing every process into a grid.

Keep a single home for each requirement. A rule constrains behavior; a process step explains an actor's work; an acceptance example tests it. Do not write the same behavior in a functional table, story and rule list merely to make the document look complete.

Use bold full ID headings, a blank line, then prose. Examples: **BR-001: Over-Receipt Limit**, **BPS-002: Record Delivered Quantities**, **OQ-001: Inspection Release Authority**. Related IDs may appear on a separate helper line. Preserve existing IDs on edits.

Preserving an inherited ID does not require preserving its source heading or category. A handoff may have assigned BR IDs to preparation, visibility or history capabilities. Keep those IDs traceable while moving the content to an appropriate capability/process/supporting section, without creating a duplicate requirement. If IDs must change for a combined pack, preserve a source-to-document mapping. Present long field inventories as grouped bullets when that aids review.

Use natural punctuation, avoiding em dashes and mechanical phrases such as "this section captures". Do not invent roles, approval records, legal obligations, rollout phases or source provenance. User-supplied format and terminology take precedence over these defaults.

## What belongs in the document

Include confirmed business outcomes, manual activities, controls, visibility, physical and system handoffs, scope and real constraints. A requirement can say stock must remain unavailable until inspection release; it need not select the table or queue enforcing it.

Do not automatically classify all interfaces, access or performance topics as design. "Finance receives accepted quantities and can reconcile corrections" is a business need. Protocols and database structures normally are design. If the buyer explicitly requires a technical standard, preserve it as a supplied constraint without treating a developer suggestion as a decision.

## Review checks

- **Evidence:** Can each asserted current fact or target rule be supported by supplied material or a user answer? Does "we do this today" differ from "we want this"?
- **Business pain:** Does the document preserve supplied challenges, current-software gaps, manual workarounds and affected teams, with a clear connection to the required improvement and a check? Are unmeasured impacts and unknown root causes represented honestly?
- **Applicability:** Test "all", "always" and "never" against product class, facility, location, order type and handling unit. Cold, lot-tracked and perishable are not synonyms.
- **Consistency:** Compare holds with availability, counts with intervening movements, reservations with transfers, and cancellation with physical picked stock. Resolve contradictions or retain them explicitly as questions.
- **Numbers:** Check arithmetic, cumulative partial quantities, units and boundary examples. Do not make arbitrary percentages or timings mandatory.
- **Lifecycle fidelity:** Compare each acceptance precondition with the rule's exact trigger, scope and release outcome. Do not replace "when the worker starts" with ambiguous "active", "open" or "assigned" work. Distinguish an initial selection/export from a later snapshot capture or visibility event. If timing is unresolved, keep it open instead of choosing a sequence.
- **Control evidence:** Proposed checks should cover consequential explicit prohibitions as well as successful authorized actions, such as a person attempting to approve their own count. State observable business outcomes without selecting the enforcement mechanism. Recording a start-time balance and displaying history need separate coverage when their timing matters.
- **Completeness:** For selected workflows, cover trigger/retrigger, responsible actor, normal outcome, consequential exceptions, authority, history and relevant neighbors. Do not add every optional warehouse feature.
- **Duplication:** Remove repeated policies and repeated acceptance scenarios that add no distinct check.
- **Readability:** Omit empty sections, unresolved placeholders and template instructions. An unanswered substantive question belongs in Open Questions.
- **Revision:** Merge new decisions into their natural home, remove answered questions, preserve unaffected IDs/text, and update accessible dependent examples. State what could not be updated.
- **Delivery:** Verify actual saved content and links when using tools. No external upload, sharing, publication or messages are authorized by the skill itself.

## Common failure modes

"Fill in the gaps" permits proposing options, not fabricating business confirmation. A polished draft can retain open decisions. A proposed 5% tolerance must not appear in a normative rule when finance has not agreed.

"Use best practice" does not establish FEFO, mandatory serial tracking, whole-pallet moves, a regulatory retention period or automatic rejection. Ask what is appropriate for the actual goods and operation.

"Ready to review" is not "approved". Use approval language only to the extent explicitly established by the user.
