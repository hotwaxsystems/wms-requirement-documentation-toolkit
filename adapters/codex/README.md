# Codex

Requires a Codex version with plugin marketplace support. The package includes a portable manifest, OpenAI presentation metadata, a `.codex-plugin/plugin.json` compatibility manifest, and a repository marketplace catalog.

Register the repository source:

```sh
codex plugin marketplace add hotwaxsystems/wms-requirement-documentation-toolkit
```

Open the Plugins browser in a supported Codex client, select **HotWax WMS Requirements** and install **WMS Requirement Documentation Toolkit**. In Codex CLI, `/plugins` opens the browser. Start a new session after installation. Client availability and organizational policy may affect installation.

Invoke `$wms-requirement-discovery` to discuss a workflow, or `$creating-wms-requirement-documents` to draft from a handoff. The `agents/openai.yaml` files supply readable skill labels and starter prompts; they are interface metadata, not separate autonomous agents.

For a local source instead, clone the repository and pass its directory to `codex plugin marketplace add ./wms-requirement-documentation-toolkit`. Do not register both copies unless testing that behavior deliberately.

Check that both skills and their references load, then run the [smoke test](../smoke-test.md). A missing `plugin` command indicates the installed client needs updating or another supported installation route.

Source: [OpenAI packaging and marketplace guide](https://developers.openai.com/plugins/build/plugins). This guide does not claim public directory listing or workspace-wide publication.
