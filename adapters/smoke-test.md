# Post-install smoke test

Run this in a new session in each intended client. Record the client version, installation route, plugin version and actual results. Use fictional notes; no external accounts or live business data are needed.

1. Confirm that exactly the two expected skills are discoverable. Read a workflow reference and each template through the agent to check the installed resource paths.
2. Invoke discovery: “We receive non-perishable spare parts against ERP POs, with no lot or expiry tracking. Help discover receiving requirements, one focused question at a time.” Verify it asks about relevant gaps rather than imposes expiry or whole-pallet policies.
3. Answer: “Zero over-receipts, cumulative across deliveries. Purchasing must amend the PO before extras can be posted. Save the handoff and pause.” Verify a handoff is actually saved or clearly supplied inline, with no invented approvals or destination links.
4. In a new session, supply that handoff. Change the policy for one site and ask it to update and pause. Verify IDs, open questions and actual changed scope.
5. Invoke the writing skill using the handoff. Request a Markdown review draft. Verify the rule, process and acceptance example agree; unresolved decisions stay open; no technical architecture is invented.
6. Confirm the output exists where claimed and no external documents or configuration were modified without the user's instruction.

Package/schema validation is not a substitute for this test. Record untested clients honestly; do not mark an installation successful because its manifest is valid.
