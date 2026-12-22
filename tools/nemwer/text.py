"""The marks a lesson text can use.

    **strong**   *emphasis*   $formula$   $$formula on its own line$$   - list item
    [@evidence-id]          a small number that points to a source
    [word](#term-id)        a word the learner can tap to see its meaning
    [[answer]]              a gap, only in the text of a `fill` exercise

A new line starts a new paragraph. The app never parses text: it gets the blocks made here.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

ID = r"[a-z0-9]+(?:-[a-z0-9]+)*"

_TOKEN = re.compile(
    rf"""
      \\(?P<escaped>[$*\[\]\\`_#<>-])
    | \$(?P<maths>(?:\\.|[^$\\])+)\$
    | \[@(?P<cite>[^\]]*)\]
    | \[\[(?P<gap>.*?)\]\]
    | (?P<image>!\[)
    | \[(?P<label>[^\]]+)\]\((?P<target>[^)]*)\)
    | (?P<strong>\*\*)
    | (?P<emphasis>\*)
    | (?P<html></?[A-Za-z][^<>]*>)
    | (?P<url>https?://\S+)
    | (?P<dollar>\$)
    """,
    re.VERBOSE,
)
_MATHS_OUTSIDE = re.compile(r"[\w)]\^[\w({-]|[\u2070-\u209f\u00b2\u00b3\u00b9]")


@dataclass
class TextProblem:
    rule: str
    message: str


@dataclass
class Text:
    blocks: list[dict] = field(default_factory=list)
    problems: list[TextProblem] = field(default_factory=list)
    cites: list[str] = field(default_factory=list)
    terms: list[str] = field(default_factory=list)
    maths: list[str] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)

    @property
    def plain(self) -> str:
        """The words alone, for screen reader labels, searches and word counts."""
        lines = []
        for block in self.blocks:
            if block["type"] == "formula":
                lines.append(block["tex"])
            elif block["type"] == "list":
                lines.extend(_plain(item) for item in block["items"])
            else:
                lines.append(_plain(block["content"]))
        return "\n".join(lines)

    @property
    def words(self) -> int:
        count = 0
        for block in self.blocks:
            if block["type"] == "formula":
                count += 1
            else:
                for content in block["items"] if block["type"] == "list" else [block["content"]]:
                    count += len(_plain(content, formula="x").split())
        return count


def _plain(content: list[dict], formula: str | None = None) -> str:
    out = []
    for piece in content:
        kind = piece["type"]
        if kind in ("text", "term"):
            out.append(piece["text"])
        elif kind == "maths":
            out.append(formula or piece["tex"])
        elif kind in ("strong", "emphasis"):
            out.append(_plain(piece["content"], formula))
        elif kind == "gap":
            out.append("___")
    return "".join(out)


def parse(source: str, gaps: bool = False) -> Text:
    text = Text()
    for line in source.split("\n"):
        line = line.strip()
        if not line:
            continue
        if re.match(r"#+\s", line):
            _report(text, "text/heading", "A text has no headings. Use the title of the step.")
            continue
        formula = re.fullmatch(r"\$\$(.+)\$\$", line)
        if formula:
            tex = formula[1].strip()
            text.maths.append(tex)
            text.blocks.append({"type": "formula", "tex": tex})
        elif line.startswith("- "):
            item = _inline(line[2:], text, gaps)
            if text.blocks and text.blocks[-1]["type"] == "list":
                text.blocks[-1]["items"].append(item)
            else:
                text.blocks.append({"type": "list", "items": [item]})
        else:
            text.blocks.append({"type": "paragraph", "content": _inline(line, text, gaps)})
    return text


def _report(text: Text, rule: str, message: str) -> None:
    text.problems.append(TextProblem(rule, message))


def _inline(source: str, text: Text, gaps: bool) -> list[dict]:
    root: list[dict] = []
    # each open mark: its name and the list its content goes to
    stack: list[tuple[str, list[dict]]] = [("", root)]
    position = 0
    for match in _TOKEN.finditer(source):
        _words(stack[-1][1], source[position : match.start()], text)
        position = match.end()
        kind = match.lastgroup
        out = stack[-1][1]
        if kind == "escaped":
            _add_text(out, match["escaped"])
        elif kind == "maths":
            tex = match["maths"].strip()
            if "[[" in tex:
                message = "A gap can't sit inside a formula. End the formula before the gap and start a new one after it."
                _report(text, "text/gap", message)
            text.maths.append(tex)
            out.append({"type": "maths", "tex": tex})
        elif kind == "cite":
            if re.fullmatch(ID, match["cite"]):
                text.cites.append(match["cite"])
                out.append({"type": "cite", "evidence": match["cite"]})
            else:
                message = f"“[@{match['cite']}]” is not a citation. Write the id of an entry under `evidence`, such as [@cat-story]."
                _report(text, "text/citation", message)
        elif kind == "gap":
            if gaps:
                out.append({"type": "gap", "index": len(text.gaps)})
                text.gaps.append(match["gap"].strip())
            else:
                _report(text, "text/gap", "Gaps ([[…]]) belong only in the `text` of a `fill` exercise.")
        elif kind == "image":
            _report(text, "text/image", "Pictures go in `visual`, not in the text.")
        elif kind == "target":
            term = re.fullmatch(rf"#({ID})", match["target"])
            if term:
                text.terms.append(term[1])
                out.append({"type": "term", "term": term[1], "text": match["label"]})
            else:
                message = "A text can't link to web pages. Cite a source with [@evidence-id], or link a word to its meaning with [word](#term-id)."
                _report(text, "text/link", message)
                _add_text(out, match["label"])
        elif kind in ("strong", "emphasis"):
            if stack[-1][0] == kind:
                _, content = stack.pop()
                stack[-1][1].append({"type": kind, "content": content})
            else:
                stack.append((kind, []))
        elif kind == "html":
            if not match["html"].startswith("</"):
                message = f"HTML such as {match['html']} is not allowed. Use **strong** or *emphasis*."
                _report(text, "text/html", message)
        elif kind == "url":
            message = "A text can't hold web addresses. Add the page as a source and cite it with [@evidence-id]."
            _report(text, "text/link", message)
        elif kind == "dollar":
            _report(text, "text/unclosed", r"A formula opens with $ but never closes. For money, write \$.")
    _words(stack[-1][1], source[position:], text)
    while len(stack) > 1:
        kind, content = stack.pop()
        stack[-1][1].extend(content)
        _report(text, "text/unclosed", f"{'**' if kind == 'strong' else '*'} opens but never closes.")
    return root


def _words(out: list[dict], words: str, text: Text) -> None:
    if not words:
        return
    found = _MATHS_OUTSIDE.search(words)
    if found:
        message = (
            f"“{words[max(0, found.start() - 8) : found.end() + 6].strip()}” looks like a formula. "
            r"Put powers, indices and chemical formulas between $ signs, such as $10^{-31}$ or $\ce{H2O}$."
        )
        _report(text, "text/maths-outside", message)
    _add_text(out, words)


def _add_text(out: list[dict], words: str) -> None:
    if out and out[-1]["type"] == "text":
        out[-1]["text"] += words
    else:
        out.append({"type": "text", "text": words})
