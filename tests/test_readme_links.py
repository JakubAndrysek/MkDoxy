"""The root README is also exposed as docs/README.md and on PyPI."""

from pathlib import Path

import pytest
import yaml


@pytest.mark.parametrize(
    "label, target",
    [
        ("Code snippets", "snippets/"),
        ("Multiple projects", "usage/#multiple-projects"),
        ("Multiple source directories", "usage/"),
        ("Custom Jinja templates", "usage/#custom-jinja-templates"),
        ("Custom Doxygen configuration", "usage/#custom-doxygen-configuration"),
    ],
)
def test_feature_guides(label, target):
    root = Path(__file__).resolve().parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8")
    config = (root / "mkdocs.yml").read_text(encoding="utf-8")
    # Other settings use MkDocs-specific YAML tags.
    site_line = next(line for line in config.splitlines() if line.startswith("site_url:"))
    site_url = yaml.safe_load(site_line)["site_url"]
    assert f"[{label}]({site_url}{target})" in readme
