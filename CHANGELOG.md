# Changelog

## 0.1.1-wip - 2026-12-16

- README.md is now the whole paper (same content and pictures as the PDF), built by `tools/make_readme.py` from RESEARCH-NOTES, METHOD and FRAME-CHEATSHEET.
- PDF page tree flattened and linearized for previewers; content unchanged.
- New `docs/METHOD.md`: the "FX Protocol Teardown" method and toolkit (six moves, six tool sketches, worked tap example)
  merged in from the PLC Ladder workbench artifact, with its stale claims corrected (38400 not 9600, hardware now tested)
  and a new section on what the real PLC added: ACK-only trap, stale reads, predict-then-test, ACK is not done.
- The worked tap example is labelled as FX1N values from a public capture, not the FX3U clone.
- PDF gains the method as a chapter.

## 0.1.0-wip - 2026-12-16
First publication of the research as its own repo, taken from PLC Ladder 0.4.2-wip.
- Research notes from the 2026-12-16 hardware session (FX3U clone, CH340, 38400 7E1).
- Frame cheat-sheet of everything confirmed on the PLC.
- Protocol notes by date, GX test program, archive of public sources and the clone-firmware study.
- GX Works2 evidence photo (2026-12-02).
- Diagrams of the download sequence and the alternating write-enable latch.
