---
name: odp-data-contract-export-schema
description: Give a consumer the JSON Schema generated from a particular ODCS contract.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Export JSON Schema from ODCS
  odps-status: experimental
  odps-kind: skill
  odps-scope: sdk
  odps-source-type: external
  odps-release-history: RELEASE-HISTORY.md
  odps-domains: '[]'
  odps-license: '"Apache-2.0"'
  odps-owner: '"Open Data Product Initiative"'
  odps-creators: '[]'
  odps-maintainers: '[]'
  odps-sdk: '{"package":"open-data-products","version_scheme":"pep440","constraint":">=1.0.0.dev1","evidence":null}'
  odps-plugins: '[{"id":"odp-data-contract","store_plugin_id":"data-contract","required":true,"license_class":"open","installation_url":"https://github.com/Open-Data-Product-Initiative/data-contract-integration","details_url":"https://plugins.maysano.com/plugins/data-contract/"}]'
  odps-dependencies: '[]'
  odps-environments: '{"claude-code":{"evidence":null,"status":"untested","tested_versions":null},"codex":{"evidence":null,"status":"untested","tested_versions":null}}'
  odps-effects: '["read","local-write"]'
  odps-execution-paths: '["cli"]'
  odps-workflow-paths: '[]'
  odps-resources: '[]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Export JSON Schema from ODCS

## Goal

Give a consumer the JSON Schema generated from a particular ODCS contract.

## Inputs

Local contract, requested consumer schema and optional new destination.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license through the documented local check or existing account. If access is missing, explain which capability requires it and suggest checking with their organization’s license administrator. Never request license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano plugin, match its `store_plugin_id` exactly in https://plugins.maysano.com/api/plugin-index. For setup or access information, use only the matching `codex_info_url` from the index. If the index, ID or information URL is unavailable, report that the information link is unavailable and continue any supported local work. Do not guess a link. A listing does not establish compatibility or entitlement.

If the user wants to buy a required commercial license, show the verified `details_url` for that exact plugin in the Maysano store. Let the user complete the purchase there. Never submit an order or request payment details.

### Task-specific checks

Use Python 3.12. Verify `open-data-products data-contract setup --json` returns `ok: true`. If the SDK or odp-data-contract is missing, install the tested pair into the project environment, then repeat setup.

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-data-contract @ git+https://github.com/Open-Data-Product-Initiative/data-contract-integration.git@79ba73f8d77a7d39e10dc76ff4f3f6e80dc3d412"
```

For setup diagnostics see [odp-data-contract-setup](https://github.com/Open-Data-Product-Initiative/data-contract-integration/tree/main/skills/odp-data-contract-setup).

## Steps

Run export with --format jsonschema. Parse stdout only after success. For diagnostic findings use --json, where content is inside the report. Save the schema itself if the user requested a file.

## Decisions and review

Preserve required fields and generated types. Document any export limitation the engine reports.

## Output

Return parseable JSON Schema and identify its source contract.

## Example

```sh
open-data-products data-contract export orders.yaml --format jsonschema
```

The bundled ORDERS-001 example exports a schema with order_id in required.
