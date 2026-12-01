# Cursor

The package includes a portable root manifest and a `.cursor-plugin/plugin.json` manifest. For local installation, use a real directory under Cursor's local plugin folder:

```sh
mkdir -p ~/.cursor/plugins/local
git clone https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit.git ~/.cursor/plugins/local/wms-requirement-documentation-toolkit
```

Do not overwrite an existing clone. Update that clone normally when needed. Avoid a symlink pointing outside the local plugin folder.

Restart Cursor or run **Developer: Reload Window**, then open **Customize** and confirm both WMS skills are present. Local imports must be permitted by your organization's policy. Avoid keeping a second marketplace installation with the same plugin name while testing.

Select the discovery skill from the available skills menu, or explicitly ask the agent to use `wms-requirement-discovery`. For drafting, select or name `creating-wms-requirement-documents` and provide the handoff. Check both reference access and generated output using the [smoke test](../smoke-test.md).

This is a local installation route, not a claim that the plugin has been accepted into Cursor's public marketplace or is available in hosted cloud agents.

Sources: [Cursor plugin installation](https://prod.cursor.com/docs/plugins), [official manifest schema](https://github.com/cursor/plugins/blob/main/schemas/plugin.schema.json). Labels and menu locations may vary by client version.
