"""The command that people and agents type."""

import json
import os
import re
import subprocess

import pytest
import yaml

from nemwer.cli import main
from nemwer.repo import Repo

from conftest import write_yaml
from test_map_reviews import review as review_map
from test_models import ANIMAL, MODEL
from test_published import commit_all, git
from test_reviews import REF, answers, form, review_everything


@pytest.fixture
def run(small, monkeypatch, capsys):
    """Runs a command inside the made-up repository. Returns the exit code and what it printed."""
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)

    def go(*words: str, folder=None):
        monkeypatch.chdir(folder or small.root)
        code = main([str(word) for word in words])
        out = capsys.readouterr()
        return code, out.out + out.err

    return go


# --- check ----------------------------------------------------------------------------------------


def test_a_lesson_that_only_waits_for_its_review_passes(run):
    code, said = run("check", REF)
    assert code == 0
    assert "review/questions" in said
    assert "drop-a-stone: checked" in said


def test_a_lesson_on_its_way_to_the_main_branch_needs_its_review(run, small):
    assert run("check", REF, "--require", "reviewed")[0] == 1
    review_everything(small)
    code, said = run("check", REF, "--require", "reviewed")
    assert code == 0 and "drop-a-stone: ready" in said


def test_only_the_expert_may_still_be_missing(run, small):
    small.subjects["subjects"][0]["expert_review"] = True
    small.save()
    review_everything(small)
    code, said = run("check", REF, "--require", "reviewed")
    assert code == 0 and "drop-a-stone: reviewed" in said


def test_a_source_with_person_check_blocks_ready_until_person_signs(run, small, tmp_path):
    small.source("checked-book", use="adapt", licence="CC-BY-4.0", ai_terms="allowed-noncommercial", kind="textbook", person_check=True)
    small.lesson["evidence"][0]["source"] = "checked-book"
    small.save()
    review_everything(small)
    assert run("check", REF, "--require", "reviewed")[0] == 0
    code, said = run("check", REF, "--require", "ready")
    assert code == 1 and "review/expert" in said and "checked-book" in said and "drop-a-stone: reviewed" in said
    sheet_text = run("sheet", REF, "expert")[1]
    filled = yaml.safe_load(sheet_text.split("```yaml\n")[-1].split("```")[0])
    filled.update(name="Dr A. Reader", role="Biochemist")
    path = tmp_path / "expert.yaml"
    path.write_text(yaml.safe_dump(filled))
    assert run("record", REF, path, "--by", "ai")[0] == 2
    assert run("record", REF, path, "--by", "person")[0] == 0
    code, said = run("check", REF, "--require", "ready")
    assert code == 0 and "drop-a-stone: ready" in said


def test_a_problem_says_where_it_is_and_what_to_do(run, small):
    small.exercise("how-far")["answer"] = 21
    small.save()
    code, said = run("check", REF)
    line = next(n for n, text in enumerate((small.lesson_dir / "lesson.yaml").read_text().splitlines(), 1) if "check: g*t" in text)
    assert code == 1
    assert "lessons/physics/drop-a-stone/lesson.yaml" in said
    assert re.search(rf"^ *{line}  error  answer/check  The check gives", said, re.MULTILINE)
    assert "drop-a-stone: draft" in said


def test_a_flagged_sentence_stops_a_lesson(run, small):
    small.step("how-far")["text"] = "Take 200 mg every day.[@fall]"
    small.save()
    code, said = run("check", REF)
    assert code == 1 and "safety/" in said


def test_check_without_a_name_looks_at_everything(run, small):
    small.unit["concepts"][1]["needs"] = ["sped"]
    small.save()
    code, said = run("check")
    assert code == 1 and "map/unknown-concept" in said and "drop-a-stone: checked" in said


def test_check_a_whole_subject(run):
    code, said = run("check", "physics")
    assert code == 0 and "drop-a-stone: checked" in said


def test_a_subject_that_has_nothing_yet(run):
    """An empty subject is not fine: whoever starts it needs to know where."""
    for command in ("check", "status"):
        code, said = run(command, "biology")
        assert code == 0 and "Biology has no map yet" in said, command
        assert "curriculum/biology/map.yaml" in said and "Everything is fine" not in said, command


def test_a_path_works_as_a_name(run, small):
    assert run("check", "lessons/physics/drop-a-stone/")[0] == 0
    assert run("check", small.lesson_dir / "lesson.yaml")[0] == 0


def test_an_unknown_lesson_gets_a_suggestion(run):
    code, said = run("check", "physics/drop-a-ston")
    assert code == 2 and "Did you mean “physics/drop-a-stone”?" in said


def test_it_works_from_a_folder_inside_the_repository(run, small):
    assert run("check", REF, folder=small.lesson_dir)[0] == 0


def test_outside_the_repository_it_says_so(run, tmp_path_factory):
    code, said = run("check", folder=tmp_path_factory.mktemp("elsewhere"))
    assert code == 2 and "curriculum/subjects.yaml" in said


def test_github_shows_problems_next_to_the_lines(run, small, monkeypatch):
    small.exercise("how-far")["answer"] = 21
    small.save()
    monkeypatch.setitem(os.environ, "GITHUB_ACTIONS", "true")
    said = run("check", REF)[1]
    assert "::error file=lessons/physics/drop-a-stone/lesson.yaml,line=" in said


def test_a_source_record_that_can_not_be_read_is_found(run, small):
    small.save()
    small.source("new-paper", use="whatever", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper")
    code, said = run("check")
    assert code == 1 and "sources/records/new-paper.yaml" in said and "whatever" in said
    code, said = run("check", "sources/records/new-paper.yaml")
    assert code == 1 and "whatever" in said and "drop-a-stone" not in said
    assert run("check", "sources/records/open-book.yaml") == (0, "Everything is fine.\n")


def test_a_record_is_named_after_its_id(run, small):
    small.save()
    small.source("new-paper", id="old-paper", use="cite-only", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper")
    code, said = run("check", "sources/records/new-paper.yaml")
    assert code == 1 and "source/file-name" in said


def test_one_map_file_can_be_checked(run, small):
    small.unit["concepts"][1]["needs"] = ["sped"]
    small.save()
    code, said = run("check", "curriculum/physics")
    assert code == 1 and "map/unknown-concept" in said and "drop-a-stone: " not in said


@pytest.fixture
def renamed(small):
    """A branch on which a step has lost the id that it has in main."""
    small.save()
    git(small, "init", "--quiet", "-b", "work")
    commit_all(small)
    git(small, "update-ref", "refs/remotes/origin/main", "HEAD")
    small.step("how-far")["id"] = "the-distance"
    small.save()
    return small


def test_check_finds_a_name_that_is_gone_from_main(run, renamed):
    for words in ([], ["physics"], [REF]):
        code, said = run("check", *words)
        assert code == 0 and "id/gone" in said and "“how-far”" in said, words
    renamed.unit["concepts"][1]["id"] = "falling-freely"
    renamed.save()
    code, said = run("check", "curriculum/physics")
    assert code == 1 and "“free-fall”" in said and "“how-far”" not in said


def test_check_says_nothing_about_names_of_others(run, renamed):
    write_yaml(renamed.root / "curriculum" / "biology" / "map.yaml", {"format": "map/1", "subject": "biology", "complete": False, "units": []})
    assert "id/gone" not in run("check", "biology")[1]


def test_check_against_another_commit(run, renamed):
    commit_all(renamed)
    git(renamed, "update-ref", "-d", "refs/remotes/origin/main")
    assert "id/gone" not in run("check", REF)[1]
    assert "id/gone" in run("check", REF, "--base", "HEAD^1")[1]
    code, said = run("check", REF, "--base", "nowhere")
    assert code == 2 and "no commit “nowhere”" in said


# --- new ------------------------------------------------------------------------------------------


def test_a_new_lesson_starts_from_its_place_on_the_map(run, small):
    small.unit["lessons"].append(
        {"id": "throw-a-stone", "title": "Throw a stone", "short": "Throw", "goal": "Throw it far.", "teaches": ["speed"]}
    )
    small.save()
    code, said = run("new", "physics/throw-a-stone")
    path = small.root / "lessons" / "physics" / "throw-a-stone" / "lesson.yaml"
    assert code == 0 and "lessons/physics/throw-a-stone/lesson.yaml" in said
    text = path.read_text()
    assert yaml.safe_load(text)["title"] == "Throw a stone"
    assert "Throw it far." in text and "speed" in text
    code, said = run("check", "physics/throw-a-stone")
    assert code == 1 and "format/" in said


def test_a_new_lesson_never_replaces_an_old_one(run, small):
    before = (small.lesson_dir / "lesson.yaml").read_text()
    code, said = run("new", REF)
    assert code == 2 and "already" in said
    assert (small.lesson_dir / "lesson.yaml").read_text() == before


def test_a_new_lesson_must_be_on_the_map(run):
    code, said = run("new", "physics/throw-a-stone")
    assert code == 2 and "curriculum/physics" in said


# --- reviews --------------------------------------------------------------------------------------


def test_a_review_goes_from_the_sheet_to_the_record(run, small, tmp_path):
    assert "How far does the stone fall in 2 seconds?" in run("sheet", REF, "questions")[1]
    path = tmp_path / "filled.yaml"
    path.write_text(yaml.safe_dump(answers(small)))
    code, said = run("record", REF, path, "--by", "ai")
    assert code == 0 and "how-far: right" in said
    assert (small.lesson_dir / "review.yaml").is_file()


def test_the_review_of_a_map_goes_from_the_sheet_to_the_record(run, small, tmp_path):
    page = run("sheet", "physics", "map")[1]
    filled = yaml.safe_load(page.split("```yaml\n")[-1].split("```")[0])
    filled["units"]["falling"] = {"verdict": "ok"}
    path = tmp_path / "map.yaml"
    path.write_text(yaml.safe_dump(filled))
    assert run("record", "physics", path, "--by", "ai") == (0, "falling: passed\n")
    assert (small.root / "curriculum" / "physics" / "review.yaml").is_file()
    code, said = run("sheet", REF, "map")
    assert code == 2 and "whole subject" in said


def test_a_map_on_its_way_to_the_main_branch_needs_its_review(run, small):
    review_everything(small)
    code, said = run("check", "physics", "--require", "reviewed")
    assert code == 1 and "review/map" in said and "drop-a-stone: ready" in said
    review_map(small)
    assert run("check", "physics", "--require", "reviewed")[0] == 0
    assert run("check", REF, "--require", "reviewed")[0] == 0


def test_a_wrong_answer_shows_at_once(run, small, tmp_path):
    path = tmp_path / "filled.yaml"
    path.write_text(yaml.safe_dump(answers(small, **{"how-far": 39.2})))
    code, said = run("record", REF, path, "--by", "ai")
    assert code == 1 and "how-far: wrong" in said


def test_a_sheet_that_can_not_be_recorded(run, small, tmp_path):
    path = tmp_path / "filled.yaml"
    filled = form(small, "sources")
    filled["seals"]["fall"] = "0" * 12
    filled["evidence"] = {"fall": {"verdict": "supported"}}
    path.write_text(yaml.safe_dump(filled))
    code, said = run("record", REF, path, "--by", "ai")
    assert code == 2 and "has changed since this sheet was made" in said
    path.write_text("sheet: [")
    assert run("record", REF, path, "--by", "ai")[0] == 2
    assert run("record", REF, tmp_path / "nothing.yaml", "--by", "ai")[0] == 2


# --- finding your way -----------------------------------------------------------------------------


def test_find_looks_through_concepts_lessons_sources_and_models(run):
    code, said = run("find", "FREE", "fall")
    assert code == 0 and "physics/free-fall" in said and "physics/speed" not in said
    assert "drop-a-stone" in run("find", "stone")[1]
    assert "open-book" in run("find", "open-book")[1]
    assert "animal  physics/falling  Ibis. An ibis folds its wings" in run("find", "ibis")[1]
    code, said = run("find", "zebra")
    assert code == 1 and "Nothing" in said


def test_status_counts_what_is_done(run, small):
    code, said = run("status")
    assert code == 0 and "Physics" in said
    row = next(line for line in said.splitlines() if "Physics" in line)
    assert [int(n) for n in row.split()[1:]] == [1, 0, 1, 0, 0]  # planned, draft, checked, reviewed, ready
    said = run("status", "physics")[1]
    assert "drop-a-stone" in said and "falling-checkpoint" in said and "planned" in said


def test_status_names_the_animals_that_still_have_to_be_modelled(run, small):
    assert "Falling things (Ibis, 3D model still to make)" in run("status", "physics")[1]
    write_yaml(small.root / "assets" / "models" / "blue-ibis" / "model.yaml", {**MODEL, **ANIMAL})
    assert "Falling things (Ibis)\n" in run("status", "physics")[1]


# --- for the app ----------------------------------------------------------------------------------


def test_build_holds_only_finished_lessons(run, small):
    code, said = run("build", "--out", "build/app")
    assert code == 0 and "0 lessons" in said
    review_everything(small)
    assert "1 lesson" in run("build", "--out", "build/app")[1]
    index = json.loads((small.root / "build" / "app" / "index.json").read_text())
    assert index["format"] == "nemwer-index/1"


def test_build_never_empties_a_folder_it_did_not_make(run, small):
    folder = small.root / "photos"
    folder.mkdir()
    (folder / "holiday.jpg").write_bytes(b"x")
    code, said = run("build", "--out", "photos")
    assert code == 2 and "photos" in said
    assert (folder / "holiday.jpg").is_file()
    assert run("build", "--out", ".")[0] == 2
    assert Repo(small.root).lesson_refs == [REF]


def test_preview_writes_a_page(run, small):
    code, said = run("preview", REF)
    page = small.root / "build" / "preview" / "physics" / "drop-a-stone.html"
    assert code == 0 and str(page.relative_to(small.root)) in said
    assert "Drop a stone" in page.read_text()


def test_preview_of_an_unreadable_lesson(run, small):
    del small.lesson["title"]
    small.save()
    code, said = run("preview", REF)
    assert code == 2 and "nemwer check physics/drop-a-stone" in said


# --- the registries -------------------------------------------------------------------------------


@pytest.fixture
def registry(small, monkeypatch):
    """Answers in place of the network."""
    from nemwer import online
    from test_online import BRIDGES, RETRACTED

    record = {"title": "Falling from bridges", "authors": ["Ada Müller"], "year": 2019, "doi": BRIDGES}
    small.source("open-book", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", **record)
    answer = {"now": (200, {"message": RETRACTED})}
    ask = online.check_sources
    monkeypatch.setattr(online, "check_sources", lambda *args, **more: ask(*args, **more, fetch=lambda *_: answer["now"]))
    return answer


def test_a_retracted_source_fails(run, registry):
    code, said = run("online")
    assert code == 1 and "source/retracted" in said and "physics/drop-a-stone" in said
    assert run("online", REF)[0] == 1


def test_without_the_network_it_says_that_nothing_was_checked(run, registry):
    registry["now"] = (0, None)
    code, said = run("online")
    assert code == 2 and "None of the 1 DOIs could be checked" in said


def test_without_the_network_for_plain_links_it_says_nothing_could_be_checked(run, small, monkeypatch):
    from nemwer import online

    small.source("open-book", use="cite-only", licence="LicenseRef-none-shown", ai_terms="none-seen", kind="web", title="Quiet site", link="https://quiet.example.org/page")
    small.save()
    ask = online.check_sources
    monkeypatch.setattr(online, "check_sources", lambda *args, **more: ask(*args, **more, fetch=lambda *_: (0, None)))
    code, said = run("online")
    assert code == 2 and "Nothing could be checked" in said


@pytest.mark.parametrize("status", [429, 403, 500])
def test_when_all_dois_fail_to_check_online_stops(run, registry, status):
    registry["now"] = (status, None)
    code, said = run("online")
    assert code == 2 and "None of the 1 DOIs could be checked" in said


@pytest.mark.parametrize("status", [403, 405])
def test_a_refusal_from_a_plain_link_is_only_a_warning(run, small, monkeypatch, status):
    from nemwer import online

    small.source("open-book", use="cite-only", licence="LicenseRef-none-shown", ai_terms="none-seen", kind="web", title="Quiet site", link="https://quiet.example.org/page")
    small.save()
    ask = online.check_sources
    monkeypatch.setattr(online, "check_sources", lambda *args, **more: ask(*args, **more, fetch=lambda *_: (status, None)))
    code, said = run("online")
    assert code == 0 and "source/not-checked" in said and "Nothing could be checked" not in said


@pytest.mark.parametrize(("quiet", "code", "words"), [(1, 0, "1 of 10 DOIs were not checked"), (2, 2, "Only 8 of 10 DOIs could be checked")])
def test_when_too_many_dois_were_not_checked_online_stops(run, small, monkeypatch, quiet, code, words):
    from nemwer import online
    from test_online import GOOD

    names = [f"paper-{n}" for n in range(10)]
    for name in names:
        small.source(name, use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", title="Falling from bridges", authors=["Ada Müller"], year=2019, doi=f"10.1000/{name}")
    small.unit["concepts"][0]["sources"] = names
    small.save()
    ask = online.check_sources

    def answer(url, *_):
        return (429, None) if any(url.endswith(name) for name in names[:quiet]) else (200, {"message": GOOD})

    monkeypatch.setattr(online, "check_sources", lambda *args, **more: ask(*args, **more, fetch=answer))
    ended, said = run("online")
    assert ended == code and words in said


def test_one_silent_host_does_not_fail_when_another_answered(run, small, monkeypatch):
    from nemwer import online
    from test_online import BRIDGES, GOOD

    small.source("open-book", use="adapt", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", title="Falling from bridges", authors=["Ada Müller"], year=2019, doi=BRIDGES)
    small.source("quiet-site", use="cite-only", licence="LicenseRef-none-shown", ai_terms="none-seen", kind="web", title="Quiet site", link="https://quiet.example.org/page")
    small.unit["concepts"][0]["sources"] = ["open-book", "quiet-site"]
    small.save()
    ask = online.check_sources
    answers = {
        "https://api.crossref.org/works/10.1000%2Fbridges.12": (200, {"message": GOOD}),
        "https://quiet.example.org/page": (0, None),
    }
    monkeypatch.setattr(online, "check_sources", lambda *args, **more: ask(*args, **more, fetch=lambda url, *_: answers.get(url, (404, None))))
    code, said = run("online")
    assert code == 0 and "source/not-checked" in said and "Nothing could be checked" not in said


@pytest.fixture
def commit(small):
    def go():
        for words in (["init", "-q"], ["add", "."], ["-c", "user.name=T", "-c", "user.email=t@example.org", "commit", "-qm", "Now"]):
            subprocess.run(["git", *words], cwd=small.root, check=True, capture_output=True)

    return go


def test_only_what_has_changed_is_looked_up(run, small, registry, commit):
    small.save()
    commit()
    code, said = run("online", "--since", "HEAD")
    assert code == 0 and "No lesson or source has changed" in said

    small.lesson["steps"][0]["title"] = "Look down again"
    small.save()
    code, said = run("online", "--since", "HEAD")
    assert code == 1 and "source/retracted" in said and "physics/drop-a-stone" in said


def test_a_new_record_is_looked_up_before_a_lesson_uses_it(run, small, registry, commit):
    small.save()
    commit()
    paper = {"title": "Falling from bridges", "authors": ["Ada Müller"], "year": 2019, "doi": "10.1000/bridges.12"}
    small.source("new-paper", use="cite-only", licence="CC-BY-4.0", ai_terms="none-seen", kind="paper", **paper)
    code, said = run("online", "--since", "HEAD")
    assert code == 1 and "sources/records/new-paper.yaml" in said and "open-book" not in said


def test_a_commit_that_does_not_exist(run, small, registry, commit):
    small.save()
    commit()
    code, said = run("online", "--since", "nowhere")
    assert code == 2 and "nowhere" in said


def test_a_change_to_the_tools_of_other_scientists_is_looked_up(run, small, registry, commit):
    small.save()
    commit()
    view = {"title": "Stones", "link": "https://example.org/gone", "try": "Let go.", "shows": ["physics/free-fall"]}
    tool = {"id": "lab", "title": "Lab", "made_by": "A. Maker", "link": "https://example.org/gone", "code": "https://example.org/gone"}
    write_yaml(small.root / "curriculum" / "tools.yaml", {"format": "tools/1", "tools": [{**tool, "licence": "MIT", "checked_on": "2027-01-02", "views": [view]}]})
    registry["now"] = (404, None)
    code, said = run("online", "--since", "HEAD")
    assert code == 1 and "source/dead-link" in said and "curriculum/tools.yaml" in said
