# WMS Requirement Documentation Toolkit

By HotWax Systems.

AI agent skills, warehouse domain references, and document templates to help organizations discover and document their warehouse management system requirements.

## Status

Initial repository setup. Skills, plugin packaging, installation instructions, and examples are under development. No installable release is available yet.

## Planned Skills

- **`wms-requirement-discovery`**: Review existing documents and notes, ask focused questions, clarify warehouse processes and business rules, explore exceptions and handoffs, and create or update a discovery handoff.
- **`creating-wms-requirement-documents`**: Turn a discovery handoff or sufficiently complete source material into a business-facing requirements document. Identify unresolved questions rather than inventing policies.

## Workflow

1. Describe the warehouse operation and provide available source material.
2. Discover requirements one workflow at a time.
3. Review the findings and resolve or record open questions.
4. Preserve confirmed information in a discovery handoff.
5. Create and review the requirements document.
6. Resume discovery or revise the document as information changes.

Users with sufficiently complete source material can begin with document creation.

## Planned Supporting Material

- WMS domain references covering receiving, putaway, inventory controls, counting, replenishment, picking, packing, shipping, and applicable optional workflows.
- Warehouse terminology and examples of operating choices and exception scenarios.
- Discovery handoff and requirements document templates.
- Worked examples showing inputs, discovery conversations, and resulting documents.
- Plugin manifests and installation guidance for supported agents, verified before release.

Domain references guide discovery; they do not prescribe how every warehouse must operate. Documents should reflect the organization's confirmed requirements and clearly identify unresolved decisions.

## Scope

This toolkit focuses on business requirements discovery and documentation. Solution design, technical implementation planning, and vendor capability claims are outside its scope.
