# Warehouse terminology

Use these as starting definitions to confirm, not as a substitute for the organization's meaning. Define unfamiliar abbreviations on first use and keep one term for one concept.

| Term | Distinction to clarify |
| --- | --- |
| WMS / ERP / OMS | Warehouse execution, enterprise records, and order management may have different owners and overlapping responsibilities. |
| SKU / product / barcode | Product identity is not necessarily its scan label; one product may have several pack-level barcodes. |
| Unit / case / pallet | Identify inventory, ordering and handling units and any conversion; a pallet's quantity need not be fixed. |
| LPN / container | A tracking identifier for a load or container, not automatically a product lot or a specific physical pallet. |
| Lot / serial | A lot groups stock; a serial identifies individual units where used. Supplier lot codes may repeat across products. |
| On hand / QOH | Recorded physical quantity; clarify ownership, in-transit treatment and granularity. |
| Available / ATP | Eligible to promise or use under agreed holds, reservations and timing. Do not infer a universal formula. |
| Reserved / allocated | Commitment may be planning-level or tied to physical stock. Identify when each applies. |
| Hold / quarantine / location lock | Restriction on use, physical separation and restrictions on location activities are different controls. |
| FIFO / FEFO | First received or earliest expiring eligible stock, respectively; tie-breaks and shelf-life constraints need confirmation. |
| Replenishment / transfer | Within-operation supply to a work area versus movement between facilities, often with in-transit accountability. |
| Wave / batch / picklist / cart | Grouped release, grouped work, work instructions and physical equipment need not have one-to-one relationships. |
| Packed / dispatched / shipped | Establish actual business events, evidence and ownership instead of assuming synonymous statuses. |
| Adjustment / reversal / count variance | Correction transaction, undo/counter-entry and observed difference are separate concepts. |
| Kit / BOM / work order | Product grouping, component definition and assembly authorization may support different kit-to-stock/order models. |

Record resolved local meanings in the handoff glossary. Preserve the user's terminology when it is clear; do not introduce internal product/framework vocabulary.

When definitions alone are insufficient, use [domain clarification](domain-clarification.md) to test identity, relationships, quantity scope and changes over time with a concrete warehouse example.
