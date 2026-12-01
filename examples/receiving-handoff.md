# Receiving Discovery Handoff

## Goal And Scope

Review draft for receiving ambient, non-perishable spare parts at two warehouses. Prevent unauthorized over-receipts and reconcile accepted quantities with ERP purchasing records. Both sites use the confirmed rules below. Putaway and other workflows remain unreviewed.

## Evidence And Current Practice

Fictional brief and answers in [the discovery example](receiving-discovery.md). Current process: ERP POs, product barcode scanning and case entry. The business reviewed the target flow and requested a draft, not an approved full warehouse specification.

## Actors And Terminology

- Receiving staff identify POs, scan goods and record quantities.
- Purchasing owns PO changes and ERP receipt discrepancies.
- Warehouse supervisor owns damage disposition.
- ERP means enterprise resource planning system. PO means purchase order. Quantity limits are in cases and cumulative across receipts.

## Confirmed Target Process

Receiving staff identify the PO, scan products, enter case quantities and record damage separately. Accepted quantities follow the PO limit. Purchasing receives accepted quantities and a receiving reference against the PO line. Failed updates remain visible and can be resolved without counting a receipt twice.

## Confirmed Business Rules

**BR-001: Cumulative Receipt Limit**

Accepted cases cannot exceed the current PO quantity across all deliveries. Purchasing must amend the PO before excess quantities are posted. Receiving staff cannot override the limit.

**BR-002: Damaged Quantities**

Damaged cases are recorded separately and not accepted into usable stock. The warehouse supervisor decides disposition; available disposition choices remain unresolved.

## Acceptance Examples

Proposed review checks: PO 100, prior receipt 60, incoming 41 should prevent posting the excess until Purchasing amends the PO. A mixed accepted/damaged delivery should keep the quantities distinct. A repeated ERP update should not count the physical receipt twice. The business has not yet reviewed a detailed test procedure.

## Open Questions

**OQ-001: Damage Disposition Choices**

Which dispositions can the warehouse supervisor select, and what evidence must be retained?

**OQ-002: Cases And Inventory Units**

How are case pack sizes maintained and converted, if inventory or ERP uses a different unit?

**OQ-003: Inspection And Availability**

Is inspection required for otherwise accepted goods, and at what event do they become usable? No inspection gate has been agreed for undamaged goods.

## Review And Resume

The user confirmed the summarized target flow and requested a requirements draft. Do not reopen lot, serial or expiry scope: those are explicitly not needed for these goods. Draft with `creating-wms-requirement-documents`; retain the three questions above. Continue discovery with damage disposition when requested.
