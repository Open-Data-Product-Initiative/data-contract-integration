"""Data Contract commands exposed through the Open Data Products SDK."""

import argparse
import json
import sys
from importlib.metadata import version

from open_data_products import discover_plugins
from open_data_products.cli import main as sdk_main
from open_data_products.contracts import (
    detect_datacontract_cli,
    export_contract,
    validate_contract,
)

PLUGIN_ID = "odp-data-contract"


def main(argv=None, *, prog=PLUGIN_ID):
    argv = list(sys.argv[1:] if argv is None else argv)
    # Forward the complete argument list, including enrichment and overwrite controls.
    if argv[:1] == ["wrap-contract"]:
        return sdk_main(["product", "wrap-contract", *argv[1:]])

    parser = argparse.ArgumentParser(prog=prog)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser(
        "setup", help="Check installed SDK discovery and engine"
    )
    setup.add_argument("--json", action="store_true", help="Emit JSON (default)")
    lint = commands.add_parser("lint", help="Lint a contract with Data Contract CLI")
    lint.add_argument("contract", help="ODCS contract path or URL")
    lint.add_argument(
        "--json", action="store_true", help="Emit a JSON validation report"
    )
    export = commands.add_parser("export", help="Export a contract schema")
    export.add_argument("contract", help="ODCS contract path or URL")
    export.add_argument(
        "--format", default="jsonschema", help="Export format (default: jsonschema)"
    )
    export.add_argument(
        "--json", action="store_true", help="Emit the SDK export report"
    )
    commands.add_parser("wrap-contract", help="Draft an ODPS product from a contract")
    args = parser.parse_args(argv)
    if args.command == "setup":
        record = next(
            (item for item in discover_plugins() if item["id"] == PLUGIN_ID), {}
        )
        engine = detect_datacontract_cli()
        ok = record.get("status") == "declared" and bool(
            engine.python_package or engine.cli_executable
        )
        print(
            json.dumps(
                {
                    "plugin": PLUGIN_ID,
                    "ok": ok,
                    "sdk_version": version("open-data-products"),
                    "engine_version": engine.tool_version,
                    "capabilities": [c["id"] for c in record.get("capabilities", [])],
                },
                indent=2,
            )
        )
        return 0 if ok else 2
    if args.command == "export":
        result = export_contract(args.contract, args.format)
        if args.json:
            print(json.dumps(result.to_dict(), indent=2))
        elif result.exported:
            print(
                result.content
                if isinstance(result.content, str)
                else json.dumps(result.content, indent=2)
            )
        else:
            for finding in result.findings:
                print(finding.message, file=sys.stderr)
        return 0 if result.exported else 1
    result = validate_contract(args.contract)
    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print("Contract lint passed" if result.passed else "Contract lint failed")
        for finding in result.findings:
            print(f"{finding.severity}: {finding.message}")
    return 0 if result.passed else 1
