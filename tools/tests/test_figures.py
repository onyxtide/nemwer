"""A picture works in light and dark mode, on a small phone and for somebody who can't see it."""

import pytest

from nemwer.checks.figures import DARK, ROLES


def figure(small, old, new):
    from conftest import FIGURE

    assert old in FIGURE
    small.figure("bridge.svg", FIGURE.replace(old, new))
    return small.rules(None)


def test_a_missing_file(small):
    small.step("look-down")["visual"]["file"] = "figures/river.svg"
    assert "figure/missing" in small.rules()


def test_a_file_outside_the_lesson(small):
    small.step("look-down")["visual"]["file"] = "../../secret.svg"
    assert sorted(small.rules()) == ["figure/place", "figure/unused"]


def test_a_picture_that_no_step_shows(small):
    small.figure("spare.svg", "<svg/>")
    assert small.rules() == ["figure/unused"]


@pytest.mark.parametrize(
    ("old", "new", "rule"),
    [
        ('fill="var(--nw-blue, #2F7FD6)"', 'fill="#ff0000"', "figure/colour"),
        ('fill="var(--nw-blue, #2F7FD6)"', 'fill="var(--nw-pink)"', "figure/colour"),
        ('fill="var(--nw-blue, #2F7FD6)"', 'fill="var(--nw-blue, #123456)"', "figure/colour"),
        ('fill="var(--nw-blue, #2F7FD6)"', 'style="fill: red"', "figure/colour"),
        ('viewBox="0 0 350 280"', 'viewBox="0 0 800 600"', "figure/size"),
        ('viewBox="0 0 350 280"', 'width="350"', "figure/size"),
        ('font-size="14"', 'font-size="9"', "figure/small-text"),
        ('<circle id="stone"', '<script>alert(1)</script><circle id="stone"', "figure/unsafe"),
        ('<circle id="stone"', '<circle onclick="x()" id="stone"', "figure/unsafe"),
        ('<circle id="stone"', '<image href="https://example.org/a.png"/><circle id="stone"', "figure/unsafe"),
        ('<circle id="stone"', '<circle id="bridge"', "figure/same-id"),
        ("</svg>", "", "figure/broken"),
    ],
)
def test_slips_in_a_drawing(small, old, new, rule):
    assert figure(small, old, new) == [rule]


def test_more_than_six_labels(small):
    text = '<text x="120" y="30" fill="var(--nw-ink)">Bridge</text>'
    assert figure(small, text, text * 7) == ["figure/labels"]


def test_a_white_mouse_stays_white_in_dark_mode(small):
    """It came out navy, because every light colour turned dark. The lines on it stay dark."""
    assert figure(small, 'fill="var(--nw-blue, #2F7FD6)"', 'fill="var(--nw-white, #FFFFFF)"') == []
    assert min(bytes.fromhex(DARK["white"][1:])) > 0xE0
    assert DARK["on-gold"] == ROLES["on-gold"]


def test_none_and_transparent_are_not_colours(small):
    assert figure(small, 'fill="var(--nw-blue, #2F7FD6)"', 'fill="none"') == []


LABEL = {
    "type": "label",
    "ask": "Put the names in place.",
    "hints": ["Which part stands still?"],
    "figure": {"file": "figures/bridge.svg", "alt": "A stone falls next to a bridge."},
    "places": [
        {"part": "stone", "name": "Stone", "find": "The round thing on the right", "say": "It is in the air."},
        {"part": "bridge", "name": "Bridge deck", "find": "The long bar at the top left", "say": "It carries the road."},
    ],
    "extra": ["River"],
    "right": "All in place.",
}


def label(small, **change):
    small.step("in-order")["exercise"] = {**LABEL, **change}
    return small.rules()


def test_a_label_exercise(small):
    assert label(small) == []


def test_every_place_has_a_reply_to_a_wrong_name(small):
    places = [LABEL["places"][0], {name: value for name, value in LABEL["places"][1].items() if name != "say"}]
    assert label(small, places=places) == ["answer/no-reply"]


def test_a_part_that_is_not_in_the_drawing(small):
    places = [{**LABEL["places"][0], "part": "pebble"}, LABEL["places"][1]]
    assert label(small, places=places) == ["figure/no-such-part"]


def test_a_name_that_is_already_printed_in_the_drawing(small):
    places = [LABEL["places"][0], {**LABEL["places"][1], "name": "Bridge"}]
    assert label(small, places=places) == ["answer/given-away"]


def test_directions_that_give_the_name_away(small):
    places = [{**LABEL["places"][0], "find": "The round stone on the right"}, LABEL["places"][1]]
    assert label(small, places=places) == ["answer/given-away"]


def test_a_picture_file_must_be_small(small):
    path = small.lesson_dir / "figures" / "photo.webp"
    path.write_bytes(b"RIFF" + b"\0" * 400_000)
    small.step("look-down")["visual"]["file"] = "figures/photo.webp"
    (small.lesson_dir / "figures" / "bridge.svg").unlink()
    assert small.rules() == ["figure/heavy"]
