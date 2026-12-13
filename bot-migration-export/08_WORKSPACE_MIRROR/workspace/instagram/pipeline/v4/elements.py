"""v4 visual elements — WHAT a scene shows (declarative). The chosen FORMAT decides HOW it looks and moves.

Every `*_at` field is a spoken word of that segment ("word" or ("word", n) for the n-th occurrence). The word's
edge-tts timestamp drives the reveal, so each reveal is a voice-synced beat (checked ±0.1 s by the build).
None = visible from the scene's first frame (use that for the hook payoff on frame 0).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional, Union

WordRef = Union[None, str, tuple]


@dataclass
class Big:
    """Giant payoff text naming topic+problem ("JAVA == BUG", "= NULL FINDS 0 ROWS"). Hook scenes: text_at=None -> full size on frame 0 (no fade-in; CD 2026-10-18)."""
    text: str
    sub: str = ""                    # second line (smaller, still big)
    kicker: str = ""                 # small line above the giant text
    text_at: WordRef = None
    sub_at: WordRef = None
    stamp: str = ""                  # tilted sticker ("AT ONCE", "BUG")
    stamp_at: WordRef = None
    tone: str = "alert"              # alert | good | info
    icon: str = ""                   # optional lucide icon name drawn with the text

    def refs(self):
        return [(self.text_at, "stamp" if self.text_at else None), (self.sub_at, "pop"), (self.stamp_at, "stamp")]


@dataclass
class Code:
    """Code on screen. The snippet must be real: put the file in assets/ and add a CodeCheck to the spec."""
    lines: list
    file: str = "main.js"
    lang: str = "js"
    focus: Optional[int] = None      # 1-based line the camera zooms to
    focus_at: WordRef = None
    marks: list = field(default_factory=list)      # [(line, "bad"|"good", word)]
    label: str = ""                  # giant overlay text ("10,000 DB CALLS")
    label_at: WordRef = None
    label_tone: str = "bad"
    output: list = field(default_factory=list)     # terminal output lines (real, asserted)
    output_at: WordRef = None
    title: str = ""
    output_tone: str = ""            # 2026-10-18: "bad" = last output line red (broken result), earlier lines ink

    def refs(self):
        r = [(self.focus_at, "pop"), (self.label_at, "stamp" if self.label_tone == "bad" else "good"),
             (self.output_at, "typing")]
        r += [(w, "bad" if kind == "bad" else "good") for _, kind, w in self.marks]
        return r


@dataclass
class Flow:
    """2-4 node diagram (client -> cache -> DB). Nodes appear on their words; one node can fail (red X)."""
    nodes: list
    at: list = field(default_factory=list)         # word per node (None = visible at scene start)
    title: str = ""
    bad_node: Optional[int] = None                 # 0-based index that fails
    bad_label: str = ""
    bad_at: WordRef = None
    bad_strike: bool = True                        # 2026-10-17 CD: False = no strike line, label stays clean
    burst_at: WordRef = None                       # many request dots rush through the first edge
    burst_label: str = ""
    good: bool = False                             # the "fix" version (calm colours)
    note: str = ""                                 # short label drawn near the last edge
    note_at: WordRef = None
    gate: str = ""                                 # a gate/lock drawn on the first edge (e.g. "LOCK")
    gate_at: WordRef = None

    def refs(self):
        r = [(w, "pop") for w in self.at]
        r += [(self.bad_at, "bad"), (self.burst_at, "reveal"), (self.note_at, "pop"), (self.gate_at, "stamp")]
        return r


@dataclass
class Versus:
    """A vs B / "YOU vs SENIOR DEV" / quiz with two big choices."""
    a: str
    b: str
    a_sub: str = ""
    b_sub: str = ""
    a_label: str = "YOU"
    b_label: str = "SENIOR DEV"
    question: str = ""
    a_at: WordRef = None
    b_at: WordRef = None
    winner: Optional[str] = None     # "a" | "b"
    winner_at: WordRef = None

    def refs(self):
        return [(self.a_at, "pop"), (self.b_at, "pop"), (self.winner_at, "good")]


@dataclass
class Steps:
    """2-4 short lines that land one by one (checklist / fixes). NOT a numbered progress bar."""
    items: list
    at: list = field(default_factory=list)
    title: str = ""
    good: bool = True

    def refs(self):
        return [(w, "pop") for w in self.at]


@dataclass
class Cta:
    """Closing payoff + share line."""
    text: str
    sub: str = ""
    at: WordRef = None
    sub_at: WordRef = None

    def refs(self):
        return [(self.at, "reveal"), (self.sub_at, "pop")]


ELEMENT_TYPES = (Big, Code, Flow, Versus, Steps, Cta)
