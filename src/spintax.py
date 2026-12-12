"""Spintax + variable resolution for the VIC Clienteling Copilot.

Syntax:
  {optionA|optionB|optionC}   — spintax; deterministic per seed
  {{Variable_Name}}           — variable substitution from client context

Order of resolution:
  1. Variables first (so variable values can safely contain | or {})
  2. Spintax second (deterministic per seed + position)
"""
from __future__ import annotations

import hashlib
import re

SPINTAX_RE = re.compile(r"\{([^{}]*)\}")


def apply_variables(text: str, variables: dict) -> str:
    """Replace {{Key}} tokens with values; unknown keys become empty string."""
    def repl(m):
        key = m.group(1).strip()
        return str(variables.get(key, ""))
    return re.sub(r"\{\{([^{}]+)\}\}", repl, text)


def resolve_spintax(text: str, seed: str) -> str:
    """Deterministically choose one option from each {a|b|c} block."""
    while True:
        m = SPINTAX_RE.search(text)
        if not m:
            break
        options = [o.strip() for o in m.group(1).split("|")]
        if not options:
            text = text[: m.start()] + text[m.end():]
            continue
        key = f"{seed}::{m.start()}::{m.group(1)}"
        idx = int(hashlib.md5(key.encode("utf-8")).hexdigest(), 16) % len(options)
        text = text[: m.start()] + options[idx] + text[m.end():]
    return text


def render(text: str, variables: dict, seed: str) -> str:
    """Full pipeline: variables, then spintax, then whitespace cleanup."""
    out = apply_variables(text, variables)
    out = resolve_spintax(out, seed)
    out = re.sub(r"[ \t]+", " ", out)
    out = re.sub(r" ?\n ?", "\n", out).strip()
    return out


def pick_angle(angles: list, context: dict) -> dict:
    """
    Score each angle by its trigger weights against available context.
    context keys: trip, recent, piece, notes, sizing (values are truthy strings or '')
    """
    best, best_score = angles[0], -1
    for a in angles:
        trigger = a.get("trigger", {})
        score = sum(w for k, w in trigger.items() if context.get(k))
        if score > best_score:
            best, best_score = a, score
    return best
