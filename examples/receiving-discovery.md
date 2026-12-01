# Example: discover receiving requirements

Fictional training example. These choices are illustrative, not default warehouse policies. This example uses a short conversation; real sessions follow the user's evidence and pace.

## Starting brief

We receive ambient, non-perishable spare parts at two warehouses against purchase orders created in our ERP. Staff scan product barcodes and enter quantities in cases. We want to avoid accepting quantities the business did not authorize. We do not track lots, serials or expiry. Purchasing owns PO changes. Please help us document receiving.

## Focused discovery

**Assistant:** I understand both sites receive against ERP purchase orders, with product scans and case quantities. Lot, serial and expiry controls are not required for these goods. What should happen if a delivery would take the total received quantity above the PO quantity, including earlier deliveries?

**Business user:** Do not post the extra cases. Purchasing must amend the PO first. Receiving staff cannot override this. Both sites follow that rule.

**Assistant:** For a PO of 100 cases with 60 already received, a delivery of 41 would exceed the remaining 40. Purchasing must amend the PO before the excess can be posted, and receiving has no override. How are damaged quantities handled?

**Business user:** Staff record damaged cases separately. They are not accepted into usable stock. The warehouse supervisor decides their disposition, but we have not agreed on the disposition choices.

**Assistant:** Recorded damage is separate from accepted usable stock, with disposition owned by the warehouse supervisor. What receiving information must Purchasing get back in the ERP?

**Business user:** Accepted case quantities and the receiving reference against the PO line. Purchasing owns discrepancies. We need to know if an update failed so they can resolve it without counting a receipt twice.

**Assistant:** Here is the target flow: receiving staff identify the ERP PO, scan products, enter case quantities and separate damaged cases; accepted quantities must stay within the cumulative PO limit; Purchasing receives accepted quantities and the receipt reference, with failed updates visible for resolution. Damage disposition choices remain open. Does that reflect the requirement?

**Business user:** Yes. Save the handoff and draft the requirements. Leave pack-conversion and inspection details open if we have not covered them.

## Result

The companion [handoff](receiving-handoff.md) captures reviewed decisions and unanswered questions. The [requirements document](receiving-requirements.md) writes those decisions once, without inventing inspection policy or technology.
