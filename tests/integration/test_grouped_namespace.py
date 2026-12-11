"""Namespaces list grouped functions and enums at their existing documentation URLs."""

from html.parser import HTMLParser
from xml.etree import ElementTree

import pytest

from .project import BuildOptions, ProjectBuilder

pytestmark = pytest.mark.integration


class _Page(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.links = []
        self.ids = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "a" and "href" in attributes:
            self.links.append(attributes["href"])
        if "id" in attributes:
            self.ids.append(attributes["id"])


@pytest.mark.parametrize("grouped", [True, False])
@pytest.mark.parametrize("directory_urls", [True, False])
def test_namespace_members_keep_their_owner(build_project: ProjectBuilder, grouped: bool, directory_urls: bool) -> None:
    def prepare(root):
        if not grouped:
            source = root / "src/modes.hpp"
            lines = source.read_text(encoding="utf-8").splitlines(keepends=True)
            source.write_text("".join(line for line in lines if "@ingroup" not in line), encoding="utf-8")

    options = BuildOptions(
        api_path="reference/api" if not directory_urls else None,
        use_directory_urls=directory_urls,
    )
    project = build_project("grouped_namespace", options=options, prepare=prepare)

    def page(name):
        suffix = "/index.html" if directory_urls else ".html"
        return _Page(project.html(f"{project.api_path}/{name}{suffix}"))

    guide = page("modes_8hpp")
    for namespace in ("alpha", "beta"):
        ns = f"namespace{namespace}"
        group = f"group__{namespace}__tools"
        owner = group if grouped else ns
        target = f"../{owner}/" if directory_urls else f"{owner}.html"
        markdown = project.markdown(f"{ns}.md")
        scope_page = page(ns)
        owner_page = page(owner)
        namespace_xml = ElementTree.parse(project.xml_dir / f"{ns}.xml")
        owner_xml = ElementTree.parse(project.xml_dir / f"{owner}.xml")
        if grouped:
            assert scope_page.ids.count("grouped-members") == 1
        else:
            assert "grouped-members" not in scope_page.ids

        for kind, symbol in (("enum", "Mode"), ("function", "adjust")):
            fragment = f"{kind}-{symbol.lower()}"
            definition = owner_xml.find(f".//memberdef[@kind='{kind}'][name='{symbol}']")
            assert definition is not None
            if grouped:
                reference = namespace_xml.find(f".//member[@kind='{kind}'][name='{symbol}']")
                assert reference is not None and reference.get("refid") == definition.get("id")
                assert f"[{symbol}]({group}.md#{fragment})" in markdown
                assert scope_page.links.count(f"{target}#{fragment}") == 1
                assert fragment not in scope_page.ids
            else:
                assert f"[**{symbol}**](#{fragment})" in markdown
                assert f"#{fragment}" in scope_page.links
            assert owner_page.ids.count(fragment) == 1
            assert guide.links.count(f"{target}#{fragment}") == 1

    alpha = page("namespacealpha")
    assert alpha.ids.count("function-local") == 1
    assert "#function-local" in alpha.links
    if grouped:
        # The group renderer supplies the same canonical URL for these overloads.
        # A namespace listing must not link either overload to the wrong definition.
        alpha_xml = ElementTree.parse(project.xml_dir / "namespacealpha.xml")
        overloads = alpha_xml.findall(".//member[@kind='function'][name='step']")
        assert len({member.attrib["refid"] for member in overloads}) == 2
        assert not any("#function-step" in link for link in alpha.links)
