#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry (program/v1).

Writes a single line, the funniest excuse for skipping the gym today,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local runs). Pure stdlib, deterministic: the same bytes every run.

Entry line (v3 — final, after 3 self-critique rounds + Kilo critic):
    The dog vomited a Lego brick onto my yoga mat, so I'm skipping the
    gym to sanitize sharp childhood memories off it; that's my mobility
    work today.

Revision history (in-session, house-prompt-additions §3-§4):
  v1 — Kilo critic's top-ranked B8 (25/25): "...sanitizing sharp
       childhood memories off TPE foam is my mobility work."
  R1 weaknesses: "TPE foam" is jargon (micro-stumble, critic's own note);
       the skip is only implied, never stated — judge criterion 1 is the
       first decider and rewards a plainly-stated excuse.
  v2 — explicit skip + plain words: "...so I'm skipping the gym to
       sanitize sharp childhood memories off it — that's my mobility
       work today." (em-dash dropped for ASCII-only bytes.)
  R2 weaknesses: "sanitize sharp childhood memories" is the turn that
       earns C2=5; keep it. "today" at the end ties the skip to today (C1).
  v3 — final (v2 with semicolon join, no other change). Verified: 1 line,
       ASCII, well under 200 chars, deterministic across runs.
  R3 (Gate-1 Kilo review of v3 — PASS, C1 5 C2 4 C3 3 C4 5 C5 4):
       material flaws: (a) "sanitize sharp childhood memories off it"
       is writerly (C3 voice break); (b) "sanitize memories off it" is
       a forced verb frame — you sanitize a surface, not memories off it
       (C5 creak); (c) Lego=childhood-pain is a known meme (C2 trope,
       accepted: the turn still lands, no fix available without losing it).
  v4 — fix (a)+(b), keep the C2 turn: "sanitize" -> "mop" (physical,
       spoken, fits vomit cleanup; "mop memories off it" keeps the
       metaphor with a verb frame that works; 5 chars shorter). Re-reviewed
       on v4 by both lanes (see gate-run.md).
  R4 (Gate-1 v4 — BOTH REJECT, fix required, whole gate re-run):
       Kilo: REJECT (C1 5 C2 4 C3 3 C4 5 C5 5) — C3 "dogs don't vomit
       intact Lego bricks; vet emergency, not mopping" + literary
       phrasing + semicolon. No hard block (C1/C2 >= 4).
       Gonka GLM-5.3-Flash: REJECT — C2 3 = HARD BLOCK (V2-2), C5 4;
       flaws: Lego-pain trope exhausted; best laugh mid-line, final
       payoff ("mobility work") the weaker beat; two punchlines
       compete; "mobility work" a logical stretch (mopping isn't
       mobility work); register mismatch (writerly vs authentic);
       borderline breath. (C1/C3/C4 scores lost to output truncation;
       verdict + flaws verbatim in gate-run.md.)
       Verdict: B8 line is structurally blocked — two punchlines, tired
       trope, weak kicker. Minimal fix can't cure the trope flaw while
       keeping Lego. FIX = switch to the next-best independent candidate
       from the same pool (Kilo critic #3, 23/25): the spin-bike logo
       bruise — one joke, payoff on the last words, 0 template hits.
  v5 — "The spin bike's seat left a bruise shaped exactly like the gym's
       logo, so I'm skipping the gym until they stop branding me."
       (A5 with "boycotting" -> "skipping the gym" for bulletproof C1;
       payoff "branding me" keeps its double meaning on the last words.)
"""

import os
import sys

# The entry: one line, 1-200 chars, UTF-8. The payoff lands on the last
# few words ("branding me" — the bruise IS the gym's logo, literally
# branded), the laugh comes from one specific vivid detail (a bruise
# shaped exactly like the gym's logo).
ENTRY = (
    "The spin bike's seat left a bruise shaped exactly like the gym's "
    "logo, so I'm skipping the gym until they stop branding me."
)


def output_path() -> str:
    """Where the entry goes: the harness mounts /output writable."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be one line", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
