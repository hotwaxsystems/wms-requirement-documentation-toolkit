# Receiving Requirements: Review Draft

## Business Need

### As-Is Process And Software Context

The business reports that two warehouses receive ambient spare parts against enterprise resource planning (ERP) purchase orders (POs). Receiving staff scan product barcodes and enter case quantities. This describes current practice, not an independently verified software capability.

### Required Improvement And Scope

The business wants to prevent unauthorized extra quantities and reconcile accepted quantities with Purchasing. No specific over-receipt incidents, root cause or quantified impact were supplied. The rules below describe the confirmed target rather than imply that every current control already works that way. Lot, serial and expiry tracking are not required for the selected goods. Putaway and other workflows have not yet been reviewed.

## Actors

- **Receiving staff:** Record arriving goods and quantities against POs.
- **Purchasing:** Own PO amendments and receipt discrepancies in the ERP.
- **Warehouse supervisor:** Decide the disposition of damaged goods.

## Core Business Rules

**BR-001: Cumulative Receipt Limit**

Accepted case quantities must not exceed the current PO quantity across all deliveries. Purchasing must amend the PO before excess quantities can be posted. Receiving staff cannot override this limit. The rule applies at both warehouses.

**BR-002: Damaged Quantities**

Damaged cases must be recorded separately from accepted cases and must not enter usable stock. The warehouse supervisor decides their disposition. The permitted dispositions remain open.

## Business Process Story

**BPS-001: Identify And Record Arrivals**

Receiving staff identify the ERP PO, scan products and enter received case quantities. They distinguish damaged cases from accepted quantities before completing the receipt.

Related: BR-001, BR-002.

**BPS-002: Reconcile With Purchasing**

Purchasing receives the accepted case quantities and receiving reference against each relevant PO line. Failed updates remain visible for resolution without counting the same receipt twice.

## Acceptance Examples For Review

These checks are proposed for business review.

**AC-001: Excess After A Partial Delivery**

A PO is for 100 cases, and 60 have already been accepted. A later delivery contains 41. The excess cannot be posted until Purchasing amends the PO; receiving staff cannot override the limit.

Related: BR-001.

**AC-002: Separate Damaged Cases**

A delivery contains usable and damaged cases. The receipt distinguishes the quantities, and damaged cases do not increase usable stock. Confirm final disposition behavior after OQ-001 is answered.

Related: BR-002.

**AC-003: Repeated Receipt Update**

An update to Purchasing fails or is repeated. Purchasing can identify and resolve the discrepancy without counting the receipt twice.

Related: BPS-002.

## Open Questions

**OQ-001: Damage Disposition Choices**

Which dispositions may the warehouse supervisor select, and what supporting evidence is needed?

**OQ-002: Cases And Inventory Units**

How are pack sizes maintained and converted if inventory or the ERP uses a different unit?

**OQ-003: Inspection And Availability**

Do otherwise accepted goods require inspection, and what event makes them usable? No inspection gate for undamaged goods has been confirmed.
