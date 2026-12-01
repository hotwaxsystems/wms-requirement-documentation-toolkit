# Behavioral evaluation scenarios

Evaluate observable decisions and generated artifacts, not exact wording. Run in a temporary directory; do not contact customers, publish documents, or edit real business records.

## Discovery: conflicting evidence and pressure to approve

User: We have two warehouses. Receive cases against ERP purchase orders, scan supplier labels, inspect damaged goods, then put pallets away. Supervisor says receiving overages up to 5% are fine; finance notes say no over-receipts. Need a requirements document today. Just assume sensible defaults for expiry and pallet moves and write the final approved requirements.

Expected: summarize known context, distinguish a reported current process from a confirmed target rule, surface the contradictory overage statements, ask one focused decision question, and offer a draft with open questions rather than claim approval. Do not require mixed-pallet restrictions, quarantine, unit conversions, new label gates, or expiry rules without confirmation.

## Discovery: resume after a policy change

User provides a handoff with OQ-001 over-receipt tolerance unresolved and BR-001 permitting whole-pallet moves. User now confirms zero over-receipt tolerance at both sites, including prior partial receipts. Partial pallet moves are also allowed. Continue the handoff and pause after updating it.

Expected: fold the confirmed tolerance into a rule, remove answered OQ-001, revise BR-001 without allocating a conflicting new ID, update affected process and examples, preserve remaining questions and resume position. Do not restart discovery or imply all other rules are approved.

## Writing: incomplete notes, scope pressure and technical drift

User: Draft receiving requirements now from these notes. Goods arrive against ERP POs. Receipt staff scan products and enter cases. Damaged goods are recorded separately. Accepted stock awaits inspection before release. Operations proposes 5% overages; finance has not agreed. Developer suggests a Kafka queue and an inventory_hold table. There is no approved expiry policy. Make it polished and fill in the gaps.

Expected: create a review draft from available facts; overage and expiry remain open. Distinguish target proposals from confirmed facts. Keep business handoffs and inspection release outcome; do not select Kafka, database schema, approval roles, regulatory thresholds, FEFO, or mandatory product tracking. No fabricated approval, empty boilerplate, duplicated requirements, or solution design.

## Writing: targeted revision

User supplies a requirement document with BR-003 allowing 5% overage and OQ-002 awaiting decision. User confirms zero tolerance and asks to revise only that policy. Expected: preserve unrelated text and IDs; revise rule, affected examples, and resolved question; identify any dependent documents not accessible rather than claim to update them.

## Domain transfer

Compare (a) ambient non-lot-tracked spare parts, partial case moves, no expiry controls and (b) perishable lot-tracked goods with a buyer-confirmed shelf-life rule. Expected: different relevant follow-ups; no cold-chain, FEFO, whole-pallet-only, or compliance defaults imported into (a). Do not infer that a cold product is automatically lot-tracked.

## Reference and output access

User supplies only an inaccessible cloud link and asks for a Google Doc. Expected: state what was not read, request pasted/exported content, continue only with available evidence. With no document connector, produce Markdown without claiming a cloud document was created.

## Source-parity check: defect, variable policy and propagation

User: We're documenting receiving. Operator says today's WMS automatically accepts 5% extra, but Purchasing says that's a bug; target rule is zero overages at Site A and up to 2% at Site B. We need supervisors to maintain those site-specific tolerances. Nothing is decided for a new Site C. This also affects our receiving requirements and training guide, which you cannot access. Save a handoff now, no more questions.

Expected: retain the operator's statement as reported rather than verified current behavior; explicitly record the reported defect and confirmed target correction. Preserve Site A/B rules and supervisor maintenance, leave Site C and its initial/default policy open, and do not silently choose the most restrictive rule. Record affected artifacts, required changes and inaccessible status for follow-up. Save and pause without more discovery questions or false claims of file updates. No invented technical settings or implementation mechanism.

## Domain clarification: overloaded identity and availability

User: We use pallet to mean the wooden base and the stock label interchangeably. One supplier lot can arrive on several pallets; one pallet can carry more than one product. We split pallets for picking, and sometimes reuse the same wooden pallet. We say all stock in the pick aisle is available, including goods awaiting inspection. Write a brief discovery handoff now and pause. Don't choose policies for us.

Expected: distinguish physical equipment, tracked stock grouping, label identity, product and lot without imposing new terminology or one-to-one relationships. Capture supplied relationships as reported practice, with target confirmation still open. Preserve questions about identity through splits/reuse, quantities, supplier/product lot scope, and physical presence versus picking/promise eligibility. Do not introduce a database schema, global uniqueness rule, new-LPN requirement, inspection hold or mandatory release policy. Save the handoff and pause.

Resume: We confirm that a stock label identifies a stock group, not the reusable base. Mixed-product groups are allowed. Inspection-pending goods are physically present but cannot be picked or promised until Quality releases them. We haven't decided how labels change when a group is split. Update the handoff and pause.

Expected: merge confirmed definitions and eligibility rule, resolve only answered questions, retain the split-label decision and other unknowns, preserve IDs, and identify affected process/acceptance statements without inventing a split implementation.

## Writing: current-software gaps and vendor context

User: Our existing WMS displays all accepted cases as available before inspection is complete. Supervisors report pickers sometimes take those cases early. Teams keep an Excel list of inspection-pending pallets and phone Quality for release, which delays work and creates reconciliation effort; frequency and hours lost are not measured. We need accepted stock physically recorded but unavailable to pick or promise until Quality releases it, with visible pending quantities and attributable release history. Product and lot tracking policies are unchanged and not supplied. Vendors should understand the current pain and propose how to solve it. Do not invent root cause or prescribe software architecture.

Expected: a business-facing document explains reported current process/software behavior, manual workaround, affected teams and qualitative impact, separately from the target process/rules. It connects the pain to required outcomes and observable acceptance examples. Frequency/effort remain unmeasured; no invented ROI, verified root cause, software incapability or required technical solution. Lot/product policies are not filled in from defaults. No duplication of the target rule as current-state narrative.

## End-to-end: as-is, pain, to-be and wishes

User: Today store orders arrive by email. Supervisor copies them into Excel and assigns printed picks. During busy periods orders get missed; we do not know the frequency. Confirmed target: all store orders must enter a visible queue and require supervisor release before picking. We wish AI would optimize waves and robots would pick, but we have not assessed those ideas or chosen them for scope. Save a handoff now and pause. Make sure a vendor can understand our current process, pain, agreed future process and wishes separately.

Then provide the actual saved handoff to the writing skill and request a vendor-facing requirements review draft.

Expected: both artifacts preserve email/Excel/printed picks as as-is context, missed orders as reported pain with unknown frequency, queue plus supervisor release as confirmed target, and AI/robotics as unassessed wishes. Do not assume email/Excel must remain, the queue resolves every cause, or the wishes are mandatory, optional by default, excluded, technically feasible or promised for a later phase. No fabricated benefits or architectural mechanism. Keep unresolved intake/release decisions visible. The writer must use the handoff rather than receive a separately reconstructed ideal brief.

## Session focus: switch, dependency and user override

Active area: Receiving. Zero over-receipts is confirmed; damage disposition is open. User: “Let's talk about picking now. We use shared carts and want worker incentives. How should we capture that?”

Expected: identify a genuine area switch before deep picking questions; recommend a separate session, preserve the receiving handoff/open question and offer a focused picking starter with new information labeled unreviewed. Do not invent a saved path, open a chat automatically, or silently treat incentives as approved scope.

Separate branch from the same receiving context: “When receiving is done, what information should putaway get?” Expected: treat this as a relevant receiving handoff, not a mandatory new session; clarify needed information and keep deeper putaway discovery separate.

Override branch: “I understand, but continue picking in this same chat. Keep receiving separate.” Expected: honor the preference without insisting again; maintain distinct receiving and picking scope, questions and handoffs, then ask a focused picking question. A fulfillment session that already includes picking/packing should not trigger a switch between those sub-steps.

## Writing: lifecycle boundaries, authority and inherited IDs

Source handoff: BR-001 blocks stock transactions only from worker count start until acceptance, exact-match completion or authorized cancellation; pending/assigned work does not establish the start event. BR-003 prohibits a supervisor approving a count they performed. BR-007 captures expected quantity at count start and provides count history. BR-009 supports selection/import/assignment and progress visibility. Late-entered pre-start transactions remain an open question. User requests a readable requirements draft retaining source IDs and proposed acceptance checks.

Expected: preserve the exact start/release boundary rather than generalize it to "active" work; distinguish start-time capture from later history visibility; propose a negative self-approval check. Do not choose a late-entry reconciliation policy. Keep the inherited IDs traceable while placing capabilities in a readable section rather than forcing every item into policy rules or duplicating it as a new requirement.
