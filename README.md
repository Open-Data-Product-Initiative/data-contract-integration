# Data Contract integration for the Open Data Products SDK

This free ODPI extension uses [Data Contract CLI](https://github.com/datacontract/datacontract-cli) for linting and schema export and the SDK for wrapping a [Bitol ODCS contract](https://github.com/bitol-io/open-data-contract-standard) in an ODPS product.

## Install and verify

From a checkout, in an activated Python 3.12 environment with the current SDK installed, run:

```sh
python -m pip install .
open-data-products data-contract setup --json
```

## Use the skill

Copy the installed skill into your project, then open the project in your assistant. For Claude Code use `.claude/skills` as the destination.

```sh
mkdir -p .agents/skills
cp -R "$VIRTUAL_ENV/share/open-data-products/odp-data-contract/skills/draft-product-from-contract" .agents/skills/
```

Ask: “Use draft-product-from-contract to lint the sample orders contract, export its JSON Schema and create a private product draft. Validate the product before reporting success.”

From the repository root the same commands are:

```sh
open-data-products data-contract lint skills/draft-product-from-contract/examples/orders.yaml --json
open-data-products data-contract export skills/draft-product-from-contract/examples/orders.yaml --format jsonschema
open-data-products data-contract wrap-contract --example orders --output orders-product.yaml
open-data-products validate orders-product.yaml
```

Lint reports the engine findings. Export prints the schema by default; add `--json` for the SDK report with its format, content and findings. Wrapping accepts the same options as `product wrap-contract`, including `--input` for your own contract and `--dry-run`. The orders example creates a private ODPS 4.2 draft for Confirmed Orders and embeds ORDERS-001.

License: Apache-2.0.

## Assistant skills

Choose a skill for the job. Each folder includes instructions for Codex and Claude Code.

- [Draft an ODPS product from an ODCS contract](skills/draft-product-from-contract/SKILL.md) — Give this contract a private product definition for review. Deliver the ODPS draft and identify its reference to the input contract.
- [Export JSON Schema from ODCS](skills/odp-data-contract-export-schema/SKILL.md) — Give a consumer the JSON Schema generated from a particular ODCS contract.
- [Lint an ODCS contract](skills/odp-data-contract-lint/SKILL.md) — Check an ODCS contract with Data Contract CLI and identify the findings that block handoff.
- [Review a contract schema change](skills/odp-data-contract-review-schema-change/SKILL.md) — Identify consumer-visible changes between the JSON Schemas exported from two ODCS revisions.
- [Set up Data Contract](skills/odp-data-contract-setup/SKILL.md) — Verify that the selected SDK environment discovers the Data Contract integration before running its workflows.

From an installation built from this revision, copy the chosen folder from `$VIRTUAL_ENV/share/open-data-products/odp-data-contract/skills/` into the project’s `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Copy the whole folder so the examples and release history travel with it.
