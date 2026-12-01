# Domain clarification for warehouse requirements

Use when terminology alone cannot explain a rule: one word describes several concepts, identifiers are reused, quantities seem inconsistent, or people disagree about what a state permits. Read [terminology](terminology.md) for starting distinctions. Clarify only concepts affecting the current workflow, using business language rather than data modeling.

## Separate meaning from relationship

1. **Meaning:** What does the person mean by this term here? If two concepts share a name, propose distinguishing words and ask for confirmation. Preserve established local terms when clear.
2. **Identity:** What makes this the same product, lot, stock group, physical container or document over time? Where is an identifier unique: supplier, product, facility or organization? A label is not automatically the object it labels.
3. **Relationships:** Can one have several of the other, and can that change? Can a lot span several containers? Can one container hold several products or lots? Keep each relationship separate; mixed products does not establish that mixing lots of one product is allowed.
4. **Quantities:** What is counted, in which unit, and over which scope? Separate order, inventory and handling units. Do not add overlapping held/reserved/available balances as if they were independent buckets.
5. **Lifecycle:** What changes when goods are split, combined, moved, inspected, cancelled or returned? What identity, quantity, commitment and history must remain understandable? Ask about outcomes, not entity/field/status design.
6. **Ownership and authority:** Who owns the goods or decision, who physically holds them, and which team/system owns the record? These may differ.

For each important statement, distinguish reported current usage from a confirmed target definition or rule. A relationship observed today is not automatically approved for the future.

## Trace one concrete example

A business uses “pallet” for both a reusable wooden base and a labeled group of stock. A supplier lot spans several groups, and a group may contain several products. Follow a partial pick, a split and reuse of the wooden base. Ask what the label identifies and what must still be traceable afterward. Do not infer a permanent one-to-one base/label relationship, globally unique lot codes, or new labels after every split.

Similarly, “available in the pick aisle” may mean physically present, eligible to pick, or available to promise. Ask what actions are actually permitted for goods awaiting inspection. Do not silently rename the balance or impose a hold policy.

Use illustrative numbers only to test understanding. If a case contains 12 units, moving two cases means 24 units, but the example does not establish that buyer's pack size. Ask whether conversions are fixed, variable or absent before using them as rules.

## Preserve the understanding

In the handoff's Actors And Terminology section, record confirmed meanings, identifier scope, business relationships and relevant lifecycle implications. Keep unresolved alternatives in Open Questions. A compact relationship statement is often enough; an entity diagram, schema or architecture decision record is not required.

When a definition changes, update affected rules, examples and known dependent artifacts. The writer should fold those meanings into natural document sections or a short glossary when useful, without duplicating the same policy. Do not create a third user-facing skill or require a separate domain-modeling plugin.
