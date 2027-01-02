"""The tools of other scientists: each is credited, and it stands at the chapter whose idea it shows."""

import pytest
import yaml

from nemwer.build import index_json
from nemwer.checks import check_tools
from nemwer.online import check_sources
from nemwer.repo import Repo

from conftest import write_yaml
from test_docs import snippets

VIEW = {
    "title": "Falling stones",
    "link": "https://example.org/lab/#/stones",
    "try": "Let go of both stones and watch which one lands first.",
    "shows": ["physics/free-fall"],
}
TOOL = {
    "id": "open-lab",
    "title": "Open Lab",
    "made_by": "A. Maker",
    "link": "https://example.org/lab",
    "code": "https://example.org/lab/code",
    "licence": "MIT",
    "checked_on": "2027-01-02",
    "views": [VIEW],
}


def repo(small, *tools) -> Repo:
    small.save()
    write_yaml(small.root / "curriculum" / "tools.yaml", {"format": "tools/1", "tools": list(tools)})
    return Repo(small.root)


def rules(small, *tools) -> list[str]:
    return [problem.rule for problem in check_tools(repo(small, *tools)) if problem.level == "error"]


def unit(index: dict, name: str) -> dict:
    return next(unit for subject in index["subjects"] for unit in subject["units"] if unit["id"] == name)


def test_a_repository_without_tools_is_fine(small):
    small.save()
    assert check_tools(Repo(small.root)) == []
    assert "tools" not in unit(index_json(Repo(small.root), {}), "falling")


def test_a_tool_that_fits(small):
    assert rules(small, TOOL) == []


def test_a_tool_shows_an_idea_that_some_map_has(small):
    assert rules(small, {**TOOL, "views": [{**VIEW, "shows": ["physics/free-fal"]}]}) == ["tool/unknown-concept"]


def test_an_old_name_of_an_idea_still_leads_to_it(small):
    small.unit["concepts"][1]["aliases"] = ["dropping"]
    found = repo(small, {**TOOL, "views": [{**VIEW, "shows": ["physics/dropping"]}]})
    assert check_tools(found) == []
    assert unit(index_json(found, {}), "falling")["tools"][0]["shows"] == ["physics/free-fall"]


def test_no_two_tools_have_the_same_id(small):
    assert rules(small, TOOL, TOOL) == ["format/same-id"]


@pytest.mark.parametrize("field", ["link", "code"])
@pytest.mark.parametrize("address", ["http://example.org/lab", "https://[broken", "https:///lab", "https://?lab", "https://lab"])
def test_only_safe_addresses_that_name_a_server(small, field, address):
    assert rules(small, {**TOOL, field: address}) == ["format/value"]


def test_the_words_are_plain(small):
    assert rules(small, {**TOOL, "views": [{**VIEW, "try": "Look at $d$ and *think*."}]}) == ["text/plain"]


def test_a_chapter_gets_the_views_of_its_ideas_with_their_credit(small):
    other = {**VIEW, "title": "Both at once", "shows": ["physics/speed", "physics/free-fall"], "large_screen": True}
    found = unit(index_json(repo(small, {**TOOL, "views": [VIEW, other]}), {}), "falling")["tools"]
    assert found == [
        {
            "title": "Falling stones",
            "link": VIEW["link"],
            "try": VIEW["try"],
            "shows": ["physics/free-fall"],
            "large_screen": False,
            "tool": {"title": "Open Lab", "made_by": "A. Maker", "code": TOOL["code"], "licence": "MIT"},
        },
        {**found[1], "title": "Both at once", "shows": ["physics/speed", "physics/free-fall"], "large_screen": True},
    ]


@pytest.mark.parametrize("dead", [TOOL["link"], TOOL["code"], VIEW["link"]])
def test_a_dead_link_to_a_tool_is_found(small, dead):
    def fetch(address, want_json=True):
        return (404 if address == dead else 200), None

    found = [problem for problem in check_sources(repo(small, TOOL), fetch=fetch) if problem.path == "curriculum/tools.yaml"]
    assert [(problem.level, problem.rule) for problem in found] == [("error", "source/dead-link")]


def test_the_example_on_the_page_works(small):
    examples = [yaml.safe_load(text) for text in snippets("format.md", "yaml")]
    [example] = [part for part in examples if part.get("format") == "tools/1"]
    small.save()
    assert {view["shows"][0].split("/")[0] for tool in example["tools"] for view in tool["views"]} <= {"mathematics", "physics"}


def test_a_change_to_the_tools_has_their_links_opened(small):
    asked = []

    def fetch(address, want_json=True):
        asked.append(address)
        return 200, None

    found = repo(small, TOOL)
    check_sources(found, [], fetch=fetch)
    assert asked == []
    check_sources(found, [], fetch=fetch, tools=True)
    assert asked == [TOOL["link"], TOOL["code"], VIEW["link"]]
