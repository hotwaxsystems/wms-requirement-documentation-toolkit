# Discovery method

## Evidence before questions

Extract what the sources actually establish. Record a short locator in the working handoff, such as document heading or note date, when supplied. Do not invent interviews, citations or approval dates. If sources conflict, name both positions neutrally and ask for resolution; do not silently prefer the newest or most restrictive policy.

Separate four kinds of information:

- Reported current practice: what a person or document says happens now.
- Confirmed target rule: the user explicitly selects or confirms it for the intended process.
- Suggestion: a possible behavior offered for discussion.
- Open question: missing or contradictory information needed for a decision.

Keep evidence strength and business intent distinct. An operator report is not verified as-built behavior. Label a current observation verified only when the supplied evidence actually supports that claim, retaining its scope and locator. Identify whether the business considers it intended behavior, a reported defect to correct, or an opportunity to improve; ask when unclear. Keep the confirmed target outcome separate from the current problem. Do not drop a requirement because the present product cannot meet it.

If source notes contain a proposed mechanism, retain it as a design idea in working context only when useful; do not make it a requirement or start technical discovery. Business-level authority and control outcomes remain legitimate requirements.

When a user says "assume", offer a clearly labeled proposal for review; do not convert it into a confirmed rule. Never call a generated document approved without explicit approval by the appropriate user.

## Process first

Use [the four business views](as-is-to-be-and-wish-list.md): as-is, as-is challenges, to-be and wish list. Clarify which view an answer describes before using it as a target requirement. Discovery findings and the handoff must retain the current story and pain, not only the future rule list.

For the current activity, establish:

1. What starts it, including later changes that restart work?
2. Who acts and what do they decide, record or verify?
3. What is the successful business outcome?
4. Which rules apply, and to which product, site or order class?
5. What happens for partial quantities, missing information, damaged stock, cancellation or a failed confirmation?
6. Who can override or resolve it, and what remains visible afterward?
7. What must upstream/downstream teams or systems know?
8. If the policy varies, who may maintain it and at what business level: organization, facility, supplier, product or another scope? What initial/default rule applies where no value is defined, and when does a change take effect? Ask for the business outcome, not a configuration schema.

Consider missing-input fallback, partial success, already-issued labels/documents, and visible no-action outcomes when relevant. Do not prescribe an off/conservative default without the buyer's decision; an unanswered default remains open.

Ask only the missing, consequential questions. Avoid putting several unrelated decisions inside one question. Briefly explain unfamiliar choices and their operating consequences. Do not force discovery of irrelevant exceptions or optional advanced features.

## Test the rule with a concrete example

For an agreed over-receipt policy, use a PO for 100 cases, a 60-case first delivery and a later delivery crossing the agreed total limit. Ask what should happen and who can authorize an exception. Do not supply a tolerance as fact.

For a count variance, ask whether an operator's submission changes stock immediately or waits for review. Capture the buyer's policy, including what happens if stock moves before the count is accepted.

Use examples to expose ambiguity, not to dictate design. Track an acceptance example alongside its rule; do not duplicate the rule as a second requirement.

## Review boundary

Present a compact summary separating the as-is process/challenges, confirmed target behavior, exploratory wishes and remaining questions. Ask for confirmation only where meaningful decisions remain. If the user asks to pause, save progress immediately. If they want a draft now, draft the known portions and retain open questions.

Before a handoff, check evidence/intent distinctions, rule applicability, triggers and fallbacks, change authority/defaults, terminology, neighboring responsibilities, contradictions and affected artifacts. Use this as a completeness check, not a mandatory interview script. Keep unresolved contradictions and unknown owners visible when the user pauses; never fabricate a resolution to make the checklist pass.
