"""Reads YAML strictly, and writes it so that it is read back as it was.

Agents and people write these files by hand, so a slip must not change a lesson quietly. Words such
as `no` stay words, a key written twice is reported, text cut short by a `#` is reported, and every
value keeps its line number.
"""

from __future__ import annotations

import re
from collections.abc import Hashable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from .problems import Problem

Where = tuple[str | int, ...]

_NUMBER = re.compile(r"[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?")
_WHOLE = re.compile(r"[-+]?[0-9]+")
_WORDS = {"": None, "~": None, "null": None, "true": True, "false": False}


@dataclass
class Document:
    path: str
    data: Any = None
    problems: list[Problem] = field(default_factory=list)
    lines: dict[Where, int] = field(default_factory=dict)

    def line(self, where: Where) -> int:
        """The line of a value, or of the closest thing around it when the value is missing."""
        where = tuple(where)
        while where:
            if where in self.lines:
                return self.lines[where]
            where = where[:-1]
        return self.lines.get((), 1)


def read_file(path: Path, shown_as: str | None = None) -> Document:
    name = shown_as or str(path)
    try:
        source = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return Document(name, None, [Problem(name, 1, "yaml/broken", "The file is not UTF-8 text.")])
    return read_text(source, name)


def read_text(source: str, path: str) -> Document:
    doc = Document(path)
    try:
        node = yaml.compose(source, Loader=yaml.SafeLoader)
        if node is not None:
            doc.data = _build(node, (), doc, source.splitlines())
    except _Refused as refused:
        doc.data = None
        doc.problems = [Problem(path, refused.line, "yaml/broken", refused.message)]
    except yaml.MarkedYAMLError as error:
        doc.data = None
        doc.problems = [_broken(error, source, path)]
    return doc


class _Refused(Exception):
    def __init__(self, line: int, message: str):
        super().__init__(message)
        self.line = line
        self.message = message


def _build(node: yaml.Node, where: Where, doc: Document, source: list[str], seen: set | None = None) -> Any:
    line = node.start_mark.line + 1
    seen = seen if seen is not None else set()
    if id(node) in seen:
        raise _Refused(line, "Write the value out again instead of using an anchor (&) and an alias (*).")
    seen.add(id(node))
    doc.lines.setdefault(where, line)
    if not node.tag.startswith("tag:yaml.org,2002:") or node.tag.startswith("tag:yaml.org,2002:python"):
        raise _Refused(line, f"The tag {node.tag} is not allowed. Write plain values.")

    if isinstance(node, yaml.MappingNode):
        result: dict[Hashable, Any] = {}
        for key_node, value_node in node.value:
            key = _build(key_node, (*where, "<key>"), doc, source, seen)
            key_line = key_node.start_mark.line + 1
            if not isinstance(key, Hashable):
                raise _Refused(key_line, "A name in front of a colon must be a single word.")
            here = (*where, key)
            if key in result:
                message = f"“{key}” is written twice here. Keep one of them."
                doc.problems.append(Problem(doc.path, key_line, "yaml/duplicate", message))
            doc.lines[here] = key_line
            result[key] = _build(value_node, here, doc, source, seen)
        return result

    if isinstance(node, yaml.SequenceNode):
        return [_build(item, (*where, i), doc, source, seen) for i, item in enumerate(node.value)]

    value = _scalar(node)
    if isinstance(value, str) and node.style is None:
        end = node.end_mark
        rest = source[end.line][end.column :] if end.line < len(source) else ""
        if re.match(r"\s+#", rest):
            message = f"The text stops at the # sign, so the rest is lost: “{rest.strip()}”. Put the whole text in quotes."
            doc.problems.append(Problem(doc.path, end.line + 1, "yaml/cut-text", message))
    return value


def _scalar(node: yaml.ScalarNode) -> Any:
    text = node.value
    if node.style is not None:
        return text
    if text in _WORDS:
        return _WORDS[text]
    if _WHOLE.fullmatch(text):
        return int(text)
    if _NUMBER.fullmatch(text):
        return float(text)
    return text


def _broken(error: yaml.MarkedYAMLError, source: str, path: str) -> Problem:
    mark = error.problem_mark or error.context_mark
    line = mark.line + 1 if mark else 1
    what = error.problem or "This is not valid YAML."
    if "mapping values are not allowed" in what:
        message = "A colon followed by a space starts a new field. Put text that holds one in quotes, or use a `>-` block."
    elif "\\t" in what or "\t" in _line(source, line):
        message = "This line has a tab. Indent with spaces only."
    else:
        message = f"This is not valid YAML: {what}."
    return Problem(path, line, "yaml/broken", message)


def _line(source: str, number: int) -> str:
    lines = source.splitlines()
    return lines[number - 1] if 0 < number <= len(lines) else ""


# --- writing --------------------------------------------------------------------------------------


class _Writer(yaml.SafeDumper):
    """Puts a text in quotes when the reader above would take it for something else."""


def _quoted_if_needed(writer: yaml.SafeDumper, text: str) -> yaml.ScalarNode:
    looks_like_more = text in _WORDS or _NUMBER.fullmatch(text)
    return writer.represent_scalar("tag:yaml.org,2002:str", text, style="'" if looks_like_more else None)


_Writer.add_representer(str, _quoted_if_needed)


def write_text(content: Any, width: int = 1000) -> str:
    return yaml.dump(content, Dumper=_Writer, sort_keys=False, allow_unicode=True, width=width)
