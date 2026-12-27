"""Verify the installed plugin through the unified SDK executable."""

import json
from pathlib import Path
import subprocess
import sysconfig

import pytest
import yaml


def run(*args, cwd):
    return subprocess.run(
        ["open-data-products", *args], cwd=cwd, capture_output=True, text=True
    )


def sample():
    path = (
        Path(sysconfig.get_path("data"))
        / "share/open-data-products/odp-data-contract/skills"
    )
    assert (path / "odp-data-contract-setup/SKILL.md").is_file()
    return path / "draft-product-from-contract/examples/orders.yaml"


def test_workflow(tmp_path):
    setup = run("data-contract", "setup", "--json", cwd=tmp_path)
    assert setup.returncode == 0 and json.loads(setup.stdout)["ok"]
    lint = run("data-contract", "lint", str(sample()), "--json", cwd=tmp_path)
    assert lint.returncode == 0 and json.loads(lint.stdout)["passed"]
    schema = run(
        "data-contract", "export", str(sample()), "--format", "jsonschema", cwd=tmp_path
    )
    assert (
        schema.returncode == 0 and "order_id" in json.loads(schema.stdout)["required"]
    )
    for root in ("data-contract", "product"):
        out = tmp_path / (root + ".yaml")
        wrapped = run(
            root,
            "wrap-contract",
            "--example",
            "orders",
            "--output",
            str(out),
            cwd=tmp_path,
        )
        assert wrapped.returncode == 0, wrapped.stderr
        assert run("validate", str(out), cwd=tmp_path).returncode == 0
        doc = yaml.safe_load(out.read_text())["product"]
        assert doc["details"]["en"]["visibility"] == "private"
        assert doc["contract"]["default"]["spec"]["id"] == "ORDERS-001"
        again = run(
            root,
            "wrap-contract",
            "--example",
            "orders",
            "--output",
            str(out),
            cwd=tmp_path,
        )
        assert again.returncode != 0
    assert (tmp_path / "data-contract.yaml").read_bytes() == (
        tmp_path / "product.yaml"
    ).read_bytes()


@pytest.mark.parametrize("operation,key", [("lint", "passed"), ("export", "exported")])
def test_missing_input(tmp_path, operation, key):
    result = run("data-contract", operation, "missing.yaml", "--json", cwd=tmp_path)
    assert result.returncode != 0
    assert json.loads(result.stdout)[key] is False


def test_packaged_skill_example(tmp_path):
    import shlex

    folder = sample().parent.parent
    instructions = (folder / "SKILL.md").read_text().split("## Example\n", 1)[1]
    for command in (
        instructions.split("```sh\n", 1)[1].split("\n```", 1)[0].splitlines()
    ):
        executable, *args = shlex.split(command)
        assert executable == "open-data-products"
        result = run(
            *(arg.replace("$SKILL_DIR", str(folder)) for arg in args), cwd=tmp_path
        )
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)
    assert (
        yaml.safe_load((tmp_path / "orders-product.yaml").read_text())["product"][
            "contract"
        ]["default"]["spec"]["id"]
        == "ORDERS-001"
    )
