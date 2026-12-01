# Antigravity

The dedicated `.antigravity-plugin/plugin.json` manifest takes precedence over the portable root manifest. Both point to the same package contents; no duplicated skill copies are required.

With Antigravity CLI installed, install from GitHub:

```sh
agy plugin install https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit
```

For local validation and installation instead:

```sh
git clone https://github.com/hotwaxsystems/wms-requirement-documentation-toolkit.git
agy plugin validate ./wms-requirement-documentation-toolkit
agy plugin install ./wms-requirement-documentation-toolkit
```

Use non-strict validation for this multi-tool repository: other hosts' files and the shadowed root manifest may produce expected warnings. Errors still need correction.

Confirm installation with `agy plugin list --json`. Start a session and invoke `/wms-requirement-discovery` or `/creating-wms-requirement-documents`. Both skills should appear with the references and templates accessible.

For the standalone IDE, a project-local plugin folder can also be placed under `.agents/plugins/`; inspect loaded components in Customizations. Do not install multiple copies unnecessarily.

Run the [smoke test](../smoke-test.md). Local or GitHub installation does not mean the package is listed in the Antigravity Marketplace.

Sources: [Antigravity plugin management](https://antigravity.google/docs/plugins), [manifest and multi-tool validation](https://antigravity.google/docs/build-plugins/).
