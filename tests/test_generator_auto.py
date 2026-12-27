from html.parser import HTMLParser
from types import SimpleNamespace

import markdown
import pytest

from mkdoxy.cache import Cache
from mkdoxy.constants import Kind
from mkdoxy.doxygen import Doxygen
from mkdoxy.generatorAuto import GeneratorAuto, generate_link
from mkdoxy.generatorBase import GeneratorBase
from mkdoxy.xml_parser import XmlParser


def empty_tree():
    return SimpleNamespace(children=[])


def generate_links(tmp_path, doxygen=None) -> str:
    if doxygen is None:
        doxygen = SimpleNamespace(pages=empty_tree(), groups=empty_tree(), root=empty_tree(), files=empty_tree())
    generator = GeneratorAuto(
        generatorBase=SimpleNamespace(debug=False),
        tempDoxyDir=str(tmp_path),
        siteDir=str(tmp_path / "site"),
        apiPath="api",
        doxygen=doxygen,
        useDirectoryUrls=True,
    )

    generator.summary({})

    return (tmp_path / "api" / "links.md").read_text(encoding="utf-8")


def test_links_namespace_list_label(tmp_path):
    links = generate_links(tmp_path)

    assert "[Namespace List](namespaces.md)" in links
    assert "Namespace ListNamespace List" not in links


def test_links_top_level_items_are_not_indented(tmp_path):
    lines = generate_links(tmp_path).splitlines()

    assert lines
    assert [line for line in lines if not line.startswith("- [")] == []


def test_summary_retains_recursive_entries_in_order(tmp_path):
    def node(kind, name, *children):
        return SimpleNamespace(
            kind=kind, name=name, title=name, refid=name, children=list(children), has_programlisting=False
        )

    doxygen = SimpleNamespace(
        pages=SimpleNamespace(children=[node(Kind.PAGE, "Guide", node(Kind.PAGE, "Details"))]),
        groups=SimpleNamespace(children=[node(Kind.GROUP, "Module", node(Kind.GROUP, "Submodule"))]),
        root=SimpleNamespace(
            children=[node(Kind.NAMESPACE, "Outer", node(Kind.CLASS, "Child"), node(Kind.CLASS, "Sibling"))]
        ),
        files=SimpleNamespace(children=[node(Kind.DIR, "include", node(Kind.FILE, "header"))]),
    )
    output = generate_links(tmp_path, doxygen)
    for parent, child in (("Guide", "Details"), ("Module", "Submodule"), ("Outer", "Child"), ("include", "header")):
        assert output.count(f"]({parent}.md)") == 1
        assert output.count(f"]({child}.md)") == 1
        assert output.index(f"]({parent}.md)") < output.index(f"]({child}.md)")
    assert (
        "    - [namespace Outer](Outer.md)\n        - [class Child](Child.md)\n        - [class Sibling](Sibling.md)"
        in output
    )
    assert "_source.md" not in output


class _LabelLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str | None] = []
        self.text: list[str] = []
        self.in_link = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            self.hrefs.append(dict(attrs).get("href"))
            self.in_link = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self.in_link = False

    def handle_data(self, data: str) -> None:
        if self.in_link:
            self.text.append(data)


@pytest.mark.parametrize(
    "title",
    [
        "Guide](https://example.com/unintended) [Read more",
        "Backslash\\](https://example.com/unintended) [label",
        "<a href='https://example.com/unintended'>HTML</a>",
        "<https://example.com/unintended>",
        "__private__ *literal* `code` [brackets] & entities &#93;",
        "First line\nSecond line",
    ],
)
def test_generated_link_labels_are_literal_text(title: str) -> None:
    parser = _LabelLinks()
    parser.feed(markdown.markdown(generate_link(title, "expected.md")))
    assert parser.hrefs == ["expected.md"]
    assert "".join(parser.text) == " ".join(title.splitlines())


def _write_compound_xml(xml_dir, refid: str, kind: str, name: str, title_xml: str, extra: str = "") -> None:
    (xml_dir / f"{refid}.xml").write_text(
        f"<doxygen><compounddef id='{refid}' kind='{kind}'>"
        f"<compoundname>{name}</compoundname>"
        f"{title_xml}"
        f"{extra}"
        "<briefdescription/><detaileddescription/>"
        "</compounddef></doxygen>",
        encoding="utf-8",
    )


def test_group_and_page_titles_fallback_and_preserve_inline_text(tmp_path) -> None:
    xml_dir = tmp_path / "xml"
    xml_dir.mkdir()
    groups = [
        ("group__top_empty", "top_empty", "<title/>", "top_empty"),
        ("group__parent", "parent", "<title>Parent Group</title>", "Parent Group"),
        ("group__omitted", "omitted", "", "omitted"),
        ("group__empty", "empty", "<title/>", "empty"),
        ("group__whitespace", "whitespace", "<title>   \n  </title>", "whitespace"),
        ("group__empty_markup", "empty_markup", "<title><bold/></title>", "empty_markup"),
        (
            "group__markup",
            "markup",
            "<title><computeroutput>alpha</computeroutput> module</title>",
            "alpha module",
        ),
        (
            "group__mixed",
            "mixed",
            "<title>Core <bold>API</bold> helpers</title>",
            "Core API helpers",
        ),
        (
            "group__ref",
            "ref",
            '<title><ref refid="group__parent">Nested</ref> group</title>',
            "Nested group",
        ),
        (
            "group__characters",
            "characters",
            "<title>A <ndash/> B <mdash/> C <copy/> <uumlaut/> <trademark/></title>",
            "A – B — C © ü ™",
        ),
        ("group__nbsp", "nbsp", "<title>Non<nonbreakablespace/>breaking</title>", "Non breaking"),
    ]
    nested = [entry for entry in groups if entry[0] not in {"group__top_empty", "group__parent"}]
    index_entries = [
        f'<compound refid="{refid}" kind="group"><name>{name}</name></compound>' for refid, name, _, _ in groups
    ]
    index_entries.append('<compound refid="empty_page" kind="page"><name>empty_page</name></compound>')
    (xml_dir / "index.xml").write_text(f"<doxygenindex>{''.join(index_entries)}</doxygenindex>", encoding="utf-8")

    inner = "".join(f'<innergroup refid="{refid}">{name}</innergroup>' for refid, name, _, _ in nested)
    for refid, name, title_xml, _ in groups:
        extra = inner if refid == "group__parent" else ""
        _write_compound_xml(xml_dir, refid, "group", name, title_xml, extra=extra)
    _write_compound_xml(xml_dir, "empty_page", "page", "empty_page", "<title/>")

    cache = Cache()
    doxygen = Doxygen(str(xml_dir), parser=XmlParser(cache=cache), cache=cache)
    generator_base = GeneratorBase()
    generator = GeneratorAuto(
        generatorBase=generator_base,
        tempDoxyDir=str(tmp_path),
        siteDir=str(tmp_path / "site"),
        apiPath="api",
        doxygen=doxygen,
        useDirectoryUrls=True,
    )

    generator.summary({})
    links = (tmp_path / "api" / "links.md").read_text(encoding="utf-8")
    modules = generator_base.modules(doxygen.groups.children, {})
    parent = next(node for node in doxygen.groups.children if node.refid == "group__parent")
    parent_page = generator_base.member(parent, {})

    for refid, _, _, expected_title in groups:
        node = cache.get(refid)
        assert node.title == expected_title
        escaped_label = expected_title.replace("_", "\\_")
        assert f"[{escaped_label}]({refid}.md)" in links
        assert f"[**{expected_title}**]({refid}.md)" in modules
    for refid, _, _, expected_title in nested:
        assert f"[**{expected_title}**]({refid}.md)" in parent_page

    assert cache.get("empty_page").title == "empty_page"
    assert "[empty\\_page](empty_page.md)" in links
    assert "[None](" not in links
    assert "[**None**](" not in modules
    assert "[**None**](" not in parent_page
