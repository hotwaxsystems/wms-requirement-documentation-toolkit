# WMS Requirement Documentation Toolkit

By **HotWax Systems**.

Two AI agent skills, WMS domain guides and adaptable templates for discovering warehouse requirements and writing business-facing requirement documents.

## What you can do

- Start from warehouse notes, meeting records, an existing handoff, or a conversation.
- Work through one warehouse workflow at a time, with focused questions and concrete examples.
- Distinguish current practice, confirmed target rules, suggestions and open decisions.
- Save progress, resume later, and revise a policy without restarting discovery.
- Produce a requirements review draft that explains business processes, rules, exceptions and acceptance examples.

The toolkit does not decide company policy, approve documents, claim vendor capabilities, or design a technical implementation. WMS references describe operating choices, not features every warehouse must require.

## The two skills

| Skill | Use it when |
| --- | --- |
| [`wms-requirement-discovery`](skills/wms-requirement-discovery/SKILL.md) | You are defining requirements for a warehouse management system (WMS) and need to clarify warehouse processes, business rules, exceptions or conflicting information. Also use it to resume WMS requirements discovery. |
| [`creating-wms-requirement-documents`](skills/creating-wms-requirement-documents/SKILL.md) | You want to document the requirements for a WMS, creating, reviewing or revising a business-facing requirements document from a discovery handoff or sufficiently complete source material. |

Normal flow: **discovery → review findings → handoff → requirements document**. Complete source material can go directly to the writing skill. Unknown decisions remain questions rather than invented defaults.

Discovery owns the working handoff; the writer owns the business-facing document. Both skills are included together. The writer selectively uses the discovery skill's domain references, so retain both sibling skill directories when installing.

## Install as a plugin

### Ask your agent to install it

Open an agent that can access the environment where you want the plugin installed. Copy the prompt below and replace `[target application]` with **Codex**, **Claude Code**, **Cursor**, or **Antigravity**:

```text
Install the WMS Requirement Documentation Toolkit in [target application].

Repository:
https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit

Read the README and follow the installation guide for the target application.
Install the whole plugin, including both skills, domain references and templates.
Preserve unrelated settings and any existing installation; check before replacing it.
Verify that wms-requirement-discovery and creating-wms-requirement-documents
are discoverable and that their supporting references and templates are readable.
Report what you actually verified and any steps I need to complete manually,
such as restarting the application or enabling the plugin.
```

The agent needs file or terminal access to the target environment and permission to install there. A chat that cannot access your computer can explain the steps but cannot perform the local installation. Client installation, sign-in, organization restrictions or a restart may require your action.

Packaging checks have passed, but live installation across these applications has not yet been verified. Ask the installing agent to run the [post-install smoke test](adapters/smoke-test.md) before reporting the plugin ready to use.

### Install using the platform guide

The same two skills and supporting files are used across all platforms. Choose your agent's guide:

| Agent | Included packaging | Installation guide |
| --- | --- | --- |
| Codex | Portable manifest, OpenAI metadata, compatibility manifest and repository marketplace | [Codex](adapters/codex/README.md) |
| Claude Code | Plugin manifest and self-hosted marketplace catalog | [Claude Code](adapters/claude/README.md) |
| Cursor | Portable and Cursor manifests | [Cursor local plugin](adapters/cursor/README.md) |
| Antigravity | Dedicated Antigravity manifest | [Antigravity](adapters/antigravity/README.md) |

Keep the entire plugin folder intact; the skills share warehouse references. The `agents/openai.yaml` files provide Codex skill labels and starter prompts, not extra autonomous agents. Other hosts use their own skill interfaces.

The package includes no runtime hooks, MCP server, required API keys or installation scripts. No installer in this repository changes your settings automatically. Use the host's installation mechanism, then run the [post-install smoke test](adapters/smoke-test.md).

These guides describe repository/local installation, not acceptance into the platforms' official public catalogs. Host versions and organization policy may limit plugin installation.

## How to use it: a receiving example

The prompts and warehouse below are fictional examples. Replace the operating details with your own; the example policies are not recommendations for every warehouse. Supply notes, documents or a handoff when available. If the agent cannot open a cloud link, provide an export or paste the relevant text.

### 1. Start discovery

Select `wms-requirement-discovery` using your application's skill menu or command, then send:

```text
Use wms-requirement-discovery to help document our receiving requirements.

We operate two warehouses handling ambient, non-perishable spare parts.
Goods arrive against purchase orders created in our ERP.
Receiving staff scan product barcodes and enter quantities in cases.
We do not need lot, serial or expiry tracking for these goods.
Our goal is to prevent unauthorized extra receipts and reconcile accepted
quantities with Purchasing.

Start with receiving only. Read the notes I provide, summarize what is known,
and ask one focused question at a time. Explain unfamiliar choices with examples.
Keep current practice separate from confirmed future requirements.
Do not invent policies or start technical solution design.
```

For exact invocation syntax, use the [Codex](adapters/codex/README.md), [Claude Code](adapters/claude/README.md), [Cursor](adapters/cursor/README.md), or [Antigravity](adapters/antigravity/README.md) guide. Naming a skill in ordinary text does not itself prove the host loaded it; confirm it is available after installation.

### 2. Answer and review the workflow

The agent might ask what happens when a delivery exceeds the purchase order quantity, including earlier partial deliveries. An example business answer is:

```text
Across all deliveries, accepted cases must not exceed the PO quantity.
Purchasing must amend the PO before extra quantities can be posted.
Receiving staff cannot override that limit. Both warehouses follow this rule.
We have not decided how to handle the excess goods physically; keep that open.
```

Expect focused follow-ups on relevant gaps, such as damaged goods, case conversions and ERP reconciliation. The agent should summarize the process and rules for your review. Correct it when needed; an unanswered question should remain open rather than become a default policy.

### 3. Save progress or pause

```text
Save a receiving discovery handoff as receiving-handoff.md in our working folder
and pause. Include confirmed rules, terminology, unresolved questions,
reviewed scope and the next question. Do not mark the requirements approved.
```

If the agent cannot save files, ask it to provide the handoff inline and save that text yourself. A handoff preserves the conversation for another session; it is not the final business requirements document.

### 4. Resume with an answer

In a new session, supply the saved handoff and select the discovery skill again:

```text
Continue WMS requirement discovery from the attached receiving-handoff.md.
Do not restart the interview or re-ask settled questions.

We now confirm that Purchasing decides whether excess goods are returned
or held pending a PO amendment. Update the relevant process and open questions,
preserve existing IDs, then continue with the next unresolved receiving question.
```

The new answer should be merged into the handoff, with resolved questions removed and unrelated open decisions preserved. A change to a reviewed baseline should follow your revision preference.

### 5. Create the requirements document

When you want a business-facing draft, select `creating-wms-requirement-documents` and provide the latest handoff:

```text
Use creating-wms-requirement-documents with the attached receiving handoff.
Create a business-facing receiving requirements review draft in Markdown,
saved as receiving-requirements.md in our working folder.

Describe the business need, actors, confirmed rules, process, relevant exceptions
and concrete acceptance examples. Keep unresolved decisions in Open Questions.
Avoid repeating requirements or introducing technical architecture.
Do not claim approval or fill missing rules with assumptions.
```

If your notes are already sufficiently complete, you can start with this skill directly. Google Docs or Word output depends on the tools available to your agent; Markdown requires no document connector.

For the confirmed quantity rule, a proposed acceptance example could use a PO for 100 cases, a first receipt of 60, and a later delivery of 41. The extra case cannot be posted before Purchasing amends the PO. The document should not invent a damage-disposition or inspection policy merely to finish the example.

### 6. Review and revise

Review the draft with the people who own the workflow. To apply a changed decision, supply the current document and handoff:

```text
Revise the receiving requirements and handoff with this confirmed change:
Site B may accept up to 2% above the ordered quantity, calculated cumulatively
across receipts. Site A keeps zero tolerance.

Preserve existing IDs and unrelated text. Update affected rules and acceptance
examples, identify any newly unanswered decisions, and list other documents
that need follow-up. Do not assume rounding or exception-approval rules.
```

Repeat discovery and writing for the next relevant workflow, such as putaway or replenishment. Do not treat unreviewed workflows as approved or excluded.

### See complete worked examples

Read the fictional [receiving conversation](examples/receiving-discovery.md), [handoff](examples/receiving-handoff.md), and [resulting requirements](examples/receiving-requirements.md). The [perishable contrast](examples/perishable-contrast.md) shows how different goods lead to different questions without turning one example's policy into a universal requirement.

## Included material

- [Domain reference index](skills/wms-requirement-discovery/references/domain-index.md): receiving, putaway, inventory, counting, replenishment, picking, packing, shipping, optional workflows, people, reporting and supporting business requirements.
- [Domain clarification guide](skills/wms-requirement-discovery/references/domain-clarification.md): business identity, product/lot/container relationships, quantities, lifecycle meaning and ownership.
- [Discovery handoff template](skills/wms-requirement-discovery/assets/discovery-handoff.md).
- [Requirements document template](skills/creating-wms-requirement-documents/assets/requirements-document.md).
- [Behavioral scenarios](tests/scenarios.md) and [initial evaluation notes](tests/evaluation-notes.md).

Markdown is the default output; no account, API key, document connector or separate discovery toolkit is required by this plugin. Connected document tools can be used when available and authorized. The plugin includes no runtime hooks, MCP servers or code-execution helpers.

## Preview status and validation

Version **0.2.1** is an initial preview. Discovery, writing, resuming and domain-transfer behavior have been evaluated with independent agent runs. Portable, Cursor and Antigravity manifests have been checked against their published schemas. All platform metadata and local resource paths are checked together. Live installation in the four client applications has not been exercised in this development environment; follow the platform guide and smoke test before wider use.

To check package structure, frontmatter, local links and templates:

```sh
python3 tests/validate_package.py
```

For behavioral evaluation, use the raw inputs in `tests/scenarios.md` in a fresh session, first without and then with the relevant skill. Review actual outputs for unsupported assumptions, scope errors, contradictions and missing decisions. Static validation cannot establish behavior quality.

## Scope

This package focuses on WMS business requirements. It includes business-level integration, access, reporting and operational expectations where relevant, while leaving architecture, protocols, data models and code to solution design. It does not generate a complete RFP or replace procurement review; the requirements can inform a later RFP.

## Attribution and license

Adapted from the requirements track of HotWax Systems' [Discovery To Design Toolkit](https://github.com/hotwaxsystems/delivery-team-skills/tree/main/discovery-to-design-toolkit), with new warehouse-specific references, templates and fictional examples. See [NOTICE](NOTICE) and the [Apache-2.0 license](LICENSE).
