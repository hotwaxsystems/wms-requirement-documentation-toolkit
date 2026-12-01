# Multi-agent packaging validation

## Running checks

From the repository root, check package structure, skill frontmatter, interface metadata and local resource links:

```sh
python3 tests/validate_package.py
python3 -m unittest discover -s tests -p 'test_validate_package.py'
```

For behavioral evaluation, use the raw inputs in [the scenario catalog](scenarios.md) in a fresh session, first without and then with the relevant skill. Review actual outputs for unsupported assumptions, scope errors, contradictions and unresolved decisions. Static validation does not establish behavior quality. Record actual results in [evaluation notes](evaluation-notes.md).

## Recorded package checks

Version 0.2.0 adds platform manifests and install guides without changing the two skills' business behavior.

## Checks performed

- Portable root `plugin.json` validated with the [Agent Plugins 1.0 schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).
- `.cursor-plugin/plugin.json` validated with the [Cursor project's published schema](https://github.com/cursor/plugins/blob/main/schemas/plugin.schema.json).
- `.antigravity-plugin/plugin.json` validated with the [Antigravity schema](https://antigravity.google/schemas/v1/plugin.json).
- Codex inline presentation and compatibility-manifest interface metadata compared for equality; skill UI YAML parsed and checked for names, description lengths and skill-specific starter prompts.
- All manifest identifiers, versions and licenses checked for consistency; repository marketplace entries checked against the plugin root.
- Eight package-validator unit tests passed, including missing manifests/UI metadata, version drift and broken catalog paths.
- Local Markdown resource links checked both in the working repository and in a clean copied installation folder, preserving both skill directories.

The dependency-free validator checks a deliberate subset of fields; it does not claim to implement all provider schemas. Published-schema checks above were separate authoring checks. The schema URLs and provider docs are external and may evolve.

## Runtime limits

Claude Code, Cursor and Antigravity CLIs were unavailable in this environment. The available Codex launcher could not start because its platform binary was missing. No live install was claimed or attempted through an alternate hidden configuration path.

Provider-backed installation instructions and manifests are included, but loading, discovery and document creation still need the [smoke test](../adapters/smoke-test.md) in each intended client/version. No public marketplace acceptance or listing is claimed. The checked source content remains the same two skill folders for all platforms.
