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

## Try it in Claude Code

This repository contains a Claude Code plugin manifest. Clone it and load the local plugin for a session:

```sh
git clone https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit.git
claude --plugin-dir ./wms-requirement-documentation-toolkit
```

In that session, invoke:

```text
/wms-requirement-documentation-toolkit:wms-requirement-discovery

We operate two warehouses receiving cases against ERP purchase orders.
Help us discover receiving requirements. Use the notes I provide,
ask one focused question at a time, and keep undecided policies open.
```

After reviewing the discovery findings:

```text
/wms-requirement-documentation-toolkit:creating-wms-requirement-documents

Create a receiving requirements review draft from this handoff.
Keep unresolved decisions in Open Questions. Save it as Markdown.
```

Use the actual path to your clone when launching from another directory. Plugin skills use the plugin namespace. This local-loading approach follows the [Claude Code plugin documentation](https://code.claude.com/docs/en/plugins/overview); see the [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) for package structure. Claude Code must already be installed and configured. This is not an installation procedure for Claude web chat or Cowork.

## Use in Codex or another skills-capable agent

For Codex, place **both** skill folders under your project's `.agents/skills/` directory, retaining their contents and sibling layout. Start a new session and invoke `$wms-requirement-discovery` or `$creating-wms-requirement-documents`. Do not overwrite an existing installation without reviewing it. There is no Codex marketplace publication in this preview.

For another agent, use its documented skill-loading mechanism for the two `SKILL.md` directories and keep supporting files accessible. If it cannot discover skills, ask it to read the intended `SKILL.md` and linked references explicitly. Compatibility depends on that agent's file access and instruction support; this is not a claim of universal compatibility.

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
- [Discovery handoff template](skills/wms-requirement-discovery/assets/discovery-handoff.md).
- [Requirements document template](skills/creating-wms-requirement-documents/assets/requirements-document.md).
- [Behavioral scenarios](tests/scenarios.md) and [initial evaluation notes](tests/evaluation-notes.md).

Markdown is the default output; no account, API key, document connector or separate discovery toolkit is required by this plugin. Connected document tools can be used when available and authorized. The plugin includes no runtime hooks, MCP servers or code-execution helpers.

## Preview status and validation

Version **0.1.0** is an initial preview. Discovery, writing, resuming and domain-transfer behavior have been evaluated with independent agent runs. Installation into Claude Code has not been exercised in this development environment; the local-loading instructions are documentation-backed. Test your selected agent and representative warehouse scenarios before wider use.

To check package structure, frontmatter, local links and templates:

```sh
python3 tests/validate_package.py
```

For behavioral evaluation, use the raw inputs in `tests/scenarios.md` in a fresh session, first without and then with the relevant skill. Review actual outputs for unsupported assumptions, scope errors, contradictions and missing decisions. Static validation cannot establish behavior quality.

## Scope

This package focuses on WMS business requirements. It includes business-level integration, access, reporting and operational expectations where relevant, while leaving architecture, protocols, data models and code to solution design. It does not generate a complete RFP or replace procurement review; the requirements can inform a later RFP.

## Attribution and license

Adapted from the requirements track of HotWax Systems' [Discovery To Design Toolkit](https://github.com/hotwaxsystems/delivery-team-skills/tree/main/discovery-to-design-toolkit), with new warehouse-specific references, templates and fictional examples. See [NOTICE](NOTICE) and the [Apache-2.0 license](LICENSE).
