#!/usr/bin/env python3
"""Build README.md as the full paper (same content and pictures as the PDF).

Sources: docs/RESEARCH-NOTES.md, docs/METHOD.md, docs/FRAME-CHEATSHEET.md.
Edit those, then run:  python3 tools/make_readme.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = "0.1.1-wip"
DATE = "2026-12-16"


def fix_links(md):
    """Rewrite links that are relative to docs/ so they work from the repo root."""
    def sub(m):
        text, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#)", target):
            return m.group(0)
        target = target[3:] if target.startswith("../") else "docs/" + target
        return f"{text}({target})"
    return re.sub(r"(!?\[[^\]]*\])\(([^)\s]+)\)", sub, md)


def body(name, demote=True):
    """Drop the file's own title and byline; demote headings one level outside code."""
    lines = (ROOT / "docs" / name).read_text().splitlines()
    lines = lines[1:]  # title
    out, fence = [], False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        if demote and not fence and re.match(r"^#{1,5} ", ln):
            ln = "#" + ln
        out.append(ln)
    return fix_links("\n".join(out).strip("\n"))


def fig(src, alt, caption, width="100%"):
    return (f'<p align="center"><img src="{src}" alt="{alt}" width="{width}"><br>'
            f"<sub>{caption}</sub></p>")


notes = body("RESEARCH-NOTES.md")
# byline line of the notes is replaced by the paper byline
notes = re.sub(r"^\d{4}-\d\d-\d\d · Matthew Armstrong · PLC Ladder [^\n]*\n+", "", notes)

anchor1 = "| Special relays (M8013), timers, counters, applied instructions | Open: needs a GX capture |"
notes = notes.replace(anchor1, anchor1 + "\n\n" + fig(
    "docs/images/alternating-latch.svg", "The hidden toggle",
    "Five downloads in a row, no waits. The toggle predicted every result."), 1)

anchor2 = "- A wrong checksum gets no reply at all. A zero-length read gets an empty data frame."
notes = notes.replace(anchor2, anchor2 + "\n\n" + fig(
    "evidence/gx-works2-connected-fx3u.jpg", "GX Works2 connected to the clone",
    "GX Works2 on 2026-12-02 names the clone an FX3U/FX3UC (COM5, 38.4 kbps).", "62%"), 1)

anchor3 = "How PLC Ladder 0.4.2 handles it:"
notes = notes.replace(anchor3, fig(
    "docs/images/write-bracket.svg", "Download sequence",
    "A working download: STOP, open the bracket, write, read back, close, commit.") + "\n\n" + anchor3, 1)

for a in (anchor1, anchor2, anchor3):
    assert a in notes, a

method = body("METHOD.md")
cheat = body("FRAME-CHEATSHEET.md")
# the cheat-sheet's own copy of the bracket picture is already shown in part 1
cheat = re.sub(r"!\[write bracket\]\([^)]+\)\n?", "", cheat)

readme = f"""# FX3U clone PLC: programming-port research

**How a cheap "FX3U" clone really talks over its programming port, and the hidden toggle that makes every second download vanish.**

Matthew Armstrong ([The-Dorkknight](https://github.com/The-Dorkknight)) · {DATE} · fx-protocol-research {VERSION}

> **Work in progress.** One PLC, one session, one laptop. Everything marked *confirmed* was checked on that PLC;
> everything else is labelled as a guess. Not affiliated with Mitsubishi Electric.
> Writing to a PLC can move machinery: only do it with outputs disconnected or safe.

This page is the whole paper. The same text as a PDF: [`docs/FX3U-Clone-Research.pdf`](docs/FX3U-Clone-Research.pdf).

## Contents

1. [Research notes](#part-1-research-notes): setup, serial link, identity, address maps, program memory, the alternating write-enable, RUN/STOP, instruction encodings, open questions
2. [Method](#part-2-method-working-out-an-unknown-serial-protocol): six moves for cracking an unknown serial protocol, tool sketches, a worked tap, what the real PLC added
3. [Appendix: frame cheat-sheet](#appendix-frame-cheat-sheet)
4. [Files in this repo](#files-in-this-repo) and [licence](#licence)

---

## Part 1: Research notes

{notes}

---

## Part 2: Method: working out an unknown serial protocol

{method}

---

## Appendix: frame cheat-sheet

{cheat}

---

## Files in this repo

| File | What it is |
|---|---|
| [`docs/FX3U-Clone-Research.pdf`](docs/FX3U-Clone-Research.pdf) | This paper as a PDF |
| [`docs/RESEARCH-NOTES.md`](docs/RESEARCH-NOTES.md) | Part 1 on its own |
| [`docs/METHOD.md`](docs/METHOD.md) | Part 2 on its own |
| [`docs/FRAME-CHEATSHEET.md`](docs/FRAME-CHEATSHEET.md) | The appendix on its own |
| [`docs/PROTOCOL.md`](docs/PROTOCOL.md) | Research log by date |
| [`docs/GX-TEST-PROGRAM.md`](docs/GX-TEST-PROGRAM.md) | The flasher test program and how to capture GX writing it |
| [`archive/`](archive/README.md) | Public sources, checked frames, and the STM32 clone-firmware study (in our own words) |
| [`tools/make_readme.py`](tools/make_readme.py) | Rebuilds this page from the three docs |

The tests were run with **PLC Ladder** (ladder / schematic / logic-gate designer, monitor and probe), kept in its own repo
`plc-ladder`. This repo holds the findings, not the app.

## Licence

PolyForm Noncommercial 1.0.0, see [`LICENSE.md`](LICENSE.md).

Required Notice: Copyright Matthew Armstrong (https://github.com/The-Dorkknight)
"""

(ROOT / "README.md").write_text(readme)
print("README.md:", len(readme.splitlines()), "lines,", len(readme.split()), "words")
