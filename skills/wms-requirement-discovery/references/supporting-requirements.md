# Supporting requirements at business level

Include relevant needs in a requirements document; do not discard them merely because implementation will involve technology. Capture outcome, owner, scope and buyer-supplied target, then defer mechanisms to design.

- **Systems and reconciliation:** What information is exchanged, what business event triggers the handoff, who owns each record, what happens after duplicate or missing updates, and who resolves discrepancies? Do not select API mechanisms, message queues, database schemas or middleware. Business work queues and required information remain legitimate requirements.
- **Access and audit:** Who may view, act, approve and override at each facility? Which changes need history and how long must it be retained under the buyer's policy? Do not invent a retention duration or authentication product.
- **Devices and usability:** Relevant scanners, printers, labels, languages, units, accessibility needs and supported work environments. What should happen when a device or connection fails? Identify exact offline tasks rather than assume every transaction can run offline.
- **Performance and resilience:** Users and transactions at normal/peak load, measurable response targets, operating hours, interruption tolerance and recovery expectations. Ask for targets or record them open; do not assume 99.99% uptime or arbitrary latency.
- **Data transition:** Opening inventory, lots/containers, open orders and reservations, historical needs, reconciliation responsibility, cutover constraints and rollback outcome. Do not design migration scripts.
- **Implementation and support:** Training by role/shift/language, rollout constraints, buyer capacity, acceptance owners, support coverage and upgrade continuity. Do not invent dates, project phases or service commitments.
- **Delivery and rights, if selected:** Separate SaaS/vendor-managed/customer-managed/on-premises operation from open-source/proprietary licensing and subscription/perpetual rights. Clarify source access, modification, alternative support, upgrade control, costs and exit needs. Open source can also be offered as SaaS.

Example distinction: "Operations needs visibility of failed receipt updates and a way to resolve them without counting stock twice" is a requirement. "Publish Kafka messages into a receipt_event table" is a design proposal, not a confirmed business requirement.

Technical preferences explicitly supplied by the buyer can be retained as supplied constraints, identified as such; do not expand them into a selected design.
