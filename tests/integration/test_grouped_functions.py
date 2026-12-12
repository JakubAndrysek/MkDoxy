"""Function snippets should resolve through Doxygen's group references."""

from xml.etree import ElementTree

import pytest

from .project import BuildOptions, ProjectBuilder

pytestmark = pytest.mark.integration


@pytest.mark.parametrize("directory_urls", [True, False])
def test_grouped_function_snippets(build_project: ProjectBuilder, directory_urls: bool) -> None:
    project = build_project("grouped_functions", options=BuildOptions(use_directory_urls=directory_urls))
    global_html = project.html("guide/index.html")
    scoped_html = project.html("index.html")
    assert "Convert the global pointer." in global_html
    index = ElementTree.parse(project.xml_dir / "index.xml")
    value_id = index.find("compound[@kind='struct']").attrib["refid"]
    target = f"../api/{value_id}" + ("/" if directory_urls else ".html")
    assert f'Accepts a <a href="{target}"><strong>Value</strong></a> instance.' in global_html
    assert "An ordinary file function." in global_html
    assert "Convert inside the sample namespace." not in global_html
    assert "Convert inside the sample namespace." in scoped_html
    assert "Convert the global pointer." not in scoped_html
    for html in (global_html, scoped_html):
        assert "Convert the integer overload." not in html
        assert "MkDoxy Error" not in html
