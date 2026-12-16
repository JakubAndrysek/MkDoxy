"""The root README is also exposed as docs/README.md and on PyPI."""

import re
from pathlib import Path

import pytest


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
    site = re.search(r"^site_url: (.+)$", (root / "mkdocs.yml").read_text(encoding="utf-8"), re.MULTILINE)
    assert f"[{label}]({site[1]}{target})" in readme
