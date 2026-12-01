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
| [`wms-requirement-discovery`](skills/wms-requirement-discovery/SKILL.md) | Requirements are incomplete, conflicting or need discussion; continue or pause a discovery session. |
| [`creating-wms-requirement-documents`](skills/creating-wms-requirement-documents/SKILL.md) | You want to draft, review or revise a requirements document from a handoff or sufficiently complete source material. |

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

## Example workflow

1. Provide your business goal and available process notes. If a cloud link cannot be read, export or paste the relevant content.
2. Select a capability, such as receiving. The agent reads the relevant guide, summarizes known information and asks about consequential gaps.
3. Review the workflow, rules and examples. The agent preserves unresolved decisions instead of deciding them for you.
4. Say “Save the handoff and pause” to preserve the next question and reviewed context.
5. Provide the handoff to the writing skill to create the requirements document.
6. Review it with the responsible business people. Return with changed answers to revise the affected rules and examples.

Start with the fictional [receiving conversation](examples/receiving-discovery.md), [handoff](examples/receiving-handoff.md), and [resulting requirements](examples/receiving-requirements.md). The [perishable contrast](examples/perishable-contrast.md) shows how different goods lead to different questions, without turning one example's policy into a universal requirement.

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
