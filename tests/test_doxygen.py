"""Optional Doxygen settings must not prevent loading a valid index."""

import logging
from pathlib import Path

import pytest

from mkdoxy.cache import Cache
from mkdoxy.doxygen import Doxygen
from mkdoxy.xml_parser import XmlParser


@pytest.mark.parametrize("case", ["missing", "malformed", "unknown_encoding", "unsupported_encoding", "directory"])
def test_unavailable_doxyfile_keeps_default_footer(tmp_path: Path, caplog: pytest.LogCaptureFixture, case: str) -> None:
    (tmp_path / "index.xml").write_text("<doxygenindex/>", encoding="utf-8")
    config = tmp_path / "Doxyfile.xml"
    if case == "malformed":
        config.write_text("<doxyfile>", encoding="utf-8")
    elif case == "unknown_encoding":
        config.write_text('<?xml version="1.0" encoding="invalid-encoding"?><doxyfile/>', encoding="utf-8")
    elif case == "unsupported_encoding":
        config.write_text('<?xml version="1.0" encoding="utf-32"?><doxyfile/>', encoding="utf-8")
    elif case == "directory":
        config.mkdir()

    cache = Cache()
    with caplog.at_level(logging.WARNING, logger="mkdocs"):
        project = Doxygen(str(tmp_path), XmlParser(cache), cache)

    assert project.ctx.show_used_files
    assert ("Doxyfile.xml" in caplog.text) is (case != "missing")
