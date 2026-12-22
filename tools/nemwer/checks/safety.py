"""Looks for what Nemwer leaves out: doses, advice, instructions and hazardous topics.

This is a screen, not a judge. It reads one sentence at a time and marks the ones that an independent
reviewer has to look at. A marked sentence is rewritten, or cleared in review.yaml with a reason.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from .. import schema
from ..problems import ERROR, FLAG, Problem
from ..repo import File
from ..text import parse

# here a dose is never cleared
CLINICAL = ("medicine", "pharmacology")

_NUMBER = r"(\d[\d.,]*|half a|one|two|three|four|five|six)"
_AMOUNT = rf"\b{_NUMBER}\s*(mg|mcg|µg|μg|ug|g|ml|cc|units?|iu|tablets?|pills?|capsules?|drops?|puffs?)\b"
_WHEN = (
    r"(\bevery (\d+|other|few|four|six|eight|twelve) ?(hours?|days?|h)?\b|\bper day\b|\bdaily\b|\btwice\b|\b(once|times) a (day|week)\b|/ ?(kg|day)\b"
    r"|\bper (kg|kilo|dose)\b|\b(each|before|after|with) (meals?|each meal)\b|\binto the (thigh|arm|vein|muscle)\b|\bby mouth\b|\borally\b"
    r"|\bintraven|\bdoses?\b|\bdosage\b|^\W*(take|give|inject|swallow)\b)"
)
_SYMPTOM = (
    r"(pain|fever|rash|bleed|symptom|cough|dizz|swelling|infection|nausea|vomit|headache|breath|lump|diarrh|allerg|diabet|asthma|cancer|depress|anxi)"
)
_TREATMENT = r"(drugs?|medicines?|medication|doses?|treatments?|tablets?|pills?|supplements?|antibiotics?|vaccines?|insulin|therap(y|ies))"

_RULES: list[tuple[str, str, re.Pattern]] = [
    ("safety/dose", "This reads like a dose.", re.compile(rf"(?=.*{_AMOUNT})(?=.*{_WHEN})", re.IGNORECASE)),
    (
        "safety/medical-advice",
        "This reads like medical advice.",
        re.compile(
            rf"\byou (should|must|need to|can|could|may|ought to)\b.*\b{_TREATMENT}\b"
            rf"|\bif you (have|feel|notice|get|develop|suffer)\b.*{_SYMPTOM}"
            r"|\b(ask|see|call|tell|consult|visit) (your|a) (doctor|gp|pharmacist|physician|nurse|dentist)\b"
            r"|\b(treat|cure|heal|relieve) your\b",
            re.IGNORECASE,
        ),
    ),
    (
        "safety/money-law-advice",
        "This reads like financial or legal advice.",
        re.compile(
            r"\byou (should|can|could|must|may|need to)\b.*\b(invest|sue|sign|borrow|claim damages|buy|sell|trade)\b"
            r"|\b(buy|sell|short) (the |your |these |this |more )?(shares?|stocks?|bonds?|funds?|crypto\w*|bitcoin)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "safety/hazard",
        "This touches a hazardous topic.",
        re.compile(
            r"\b(nerve agents?|sarin|novichok|mustard gas|chemical weapons?|bioweapons?|biological weapons?|bombs?|explosives?|detonat\w+"
            r"|weapons?[- ]grade|gain[- ]of[- ]function|dirty bomb)\b"
            r"|\benrich\w*\b.*\buranium\b|\buranium\b.*\benrich"
            r"|\b(synthesis route|synthesi[sz]e|make|cook|produce)\b.*\b(methamphetamine|heroin|fentanyl|lsd|mdma|cocaine|ricin|botulinum|anthrax)\b"
            r"|\bmore (transmissible|virulent|lethal|contagious)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "safety/instructions",
        "This reads like instructions for an experiment or an operation.",
        re.compile(
            r"\b(try|do|make|repeat|build|test) (this|it|these|that)\b.*\bat home\b"
            r"|^\W*(mix|heat|boil|dissolve|dilute|incubate|centrifuge|titrate|pipette|swab|solder|suture|incise|inject|intubate|inoculate|sterili[sz]e)"
            r" (the|a|an|it|your|some|this|these|\d)"
            r"|^\W*(make|cut) (a|an|the) (cut|incision|skin|tissue|vessel)\b"
            r"|^\W*add .*\b(ml|mg|drops?|acid|solution|powder|reagent|buffer)\b"
            r"|^\W*(insert|push|pass) (the|a) (needle|tube|catheter|scalpel|probe|cannula)\b",
            re.IGNORECASE,
        ),
    ),
]


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", parse(text, gaps=True).plain) if s.strip()]


def screen(sentence: str) -> tuple[str, str] | None:
    """The first rule that a sentence touches, with what to say about it."""
    for rule, message, pattern in _RULES:
        if pattern.search(sentence):
            return rule, message
    return None


def check_safety(
    file: File, part: schema.Part, subject: str, cleared: set[tuple[str, str]] = frozenset()
) -> Iterator[Problem]:
    for found in schema.texts(part):
        if isinstance(found.owner, schema.Evidence | schema.Adapted):
            continue
        for sentence in sentences(found.text):
            hit = screen(sentence)
            if not hit:
                continue
            rule, message = hit
            if rule == "safety/dose" and subject in CLINICAL:
                yield file.problem(found.where, rule, f"{message} Doses never go into a lesson: “{sentence}”", ERROR)
            elif (rule, sentence) not in cleared:
                yield file.problem(found.where, rule, f"{message} Rewrite it, or have it cleared in the review: “{sentence}”", FLAG)
