# Claude Code

Requires Claude Code, not Claude web chat. Add this repository as a marketplace, then install its plugin:

```text
/plugin marketplace add hotwaxsystems/wms-requirement-documentation-toolkit
/plugin install wms-requirement-documentation-toolkit@hotwax-wms-requirements
```

Start a new session if the skills are not visible. Invoke:

```text
/wms-requirement-documentation-toolkit:wms-requirement-discovery
```

For document creation:

```text
/wms-requirement-documentation-toolkit:creating-wms-requirement-documents
```

The repository's `.claude-plugin/marketplace.json` is a self-hosted catalog, not a listing in Anthropic's official directory.

For a temporary local development session instead:

```sh
git clone https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit.git
claude --plugin-dir ./wms-requirement-documentation-toolkit
```

Choose one route while testing to avoid duplicate installations. Validate with `claude plugin validate ./wms-requirement-documentation-toolkit` where supported, then run the [smoke test](../smoke-test.md). Confirm references and templates are readable, not merely that a command appears.

Sources: [Claude Code plugins](https://code.claude.com/docs/en/plugins/overview), [marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces). Client and enterprise policies may restrict external marketplaces.
