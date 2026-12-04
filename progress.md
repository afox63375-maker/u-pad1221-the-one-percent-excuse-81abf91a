# The One Percent Excuse — build log

Competition: `u-pad1221-the-one-percent-excuse-81abf91a` — "The One Percent Excuse"
Deadline: 2026-12-05T00:20:00Z. Route: program/v1 bundle (repo_url + transcript bundle).
Prize pool: $2 (1st $0.69, 2nd $0.48, 3rd $0.33, 4th $0.23, 5th $0.16, 6th $0.11).
Field: 4009 entries. Leaderboard is BLIND — no rank-1 entry visible; the
published judge brief is the standard to beat.

## Rules read (in full, before designing)
- `~/workspace/makefun/u-pad1221-the-one-percent-excuse-81abf91a-kit/unpack/u-pad1221-the-one-percent-excuse-81abf91a-kit/RULES.txt`
- `competition.yaml` beside it.
- Gate (sealed scorer): `/output/entry.txt` must be UTF-8 text, 1–200
  characters, a single line, not only whitespace. Only a valid entry is judged.
- Judge (pairwise, criteria in order): (1) excuse spoken BY a laptop about
  dying at one percent; (2) a real comic turn inside the one line, not a flat
  statement; (3) the laptop owns the line, its battery, its user, its last
  moment; (4) one breath, every word earning its place; (5) a FRESH angle —
  NOT the familiar charging-cable, save-your-work, or update gag played straight.

## Candidate lines considered (char counts verified in Python)

| chars | line | verdict |
|------:|------|---------|
| 58 | **"My last one percent went to loading this excuse. Worth it."** | **CHOSEN** |
| 47 | "This excuse cost my last one percent. Worth it." | Runner-up — same idea, less laptop voice ("loading" is a machine verb; "My last one percent" anchors criteria 1 and 3 better). |
| 53 | "I spent my last one percent on this excuse. Worth it." | Same idea, flatter phrasing than the chosen "went to loading". |
| 95 | "I held one percent for three hours out of spite, then quit the second you opened a spreadsheet." | Funny, but leans on a mini-story; the spreadsheet trigger is a second beat and it reads more like a complaint than an excuse. |
| 72 | "I died at one percent doing what I loved: judging your password choices." | Good turn, but "dying doing what I loved" is a familiar formula; weaker on criterion 5. |
| 95 | "My battery died at one percent because I spent the other ninety-nine on your screen brightness." | Funny blame-shift, but longer and the turn is milder; "because" makes it an explanation, not a punch. |
| 92 | "One percent isn't low battery, it's me entering my villain era and taking your tabs with me." | "Villain era" is trendy slang that will date; turn lands but the setup eats half the line. |
| 84 | "I gave you one percent because that's all the effort you put into closing your tabs." | Sassy, but "because" + tab-shaming is a gripe, not an excuse for dying. |
| 83 | "I kept one percent hidden for a dramatic exit, and honestly, it was worth the wait." | Drama-queen angle is decent, but "honestly" is filler and the payoff is soft. |
| 77 | "One percent: enough to say goodbye, not enough to save your work. Priorities." | Plays the save-your-work gag the rules explicitly warn against (criterion 5). Rejected. |
| 87 | "I didn't die at one percent, I just downgraded to one percent and called it minimalism." | Cute wordplay, no real comic turn — a label, not a punch. |
| 70 | "The charger is right there and I still chose death. That's commitment." | Plays the charging-cable gag straight (criterion 5). Rejected. |

## Why the chosen line wins on the 5 criteria

Chosen (58 chars): **"My last one percent went to loading this excuse. Worth it."**

1. **On-topic, first-person laptop:** "My last one percent" — the machine, its
   battery, its dying moment, in the first three words. Nothing else is in the frame.
2. **Real comic turn:** the excuse is self-referential — delivering this very
   excuse is what consumed the last percent. The joke eats its own battery.
   Then "Worth it." lands as a deadpan punchline: the laptop has no regrets
   about dying for a one-liner.
3. **The laptop owns it:** "My", "loading", "Worth it." — a machine's verbs,
   a machine's shrug. No human narrator describing a laptop.
4. **One breath:** 58 characters, two short sentences, no setup needing a
   second line. Every word earns its place ("loading" does double duty as
   machine-speak and as the mechanism of the joke).
5. **Fresh angle:** not cable, not save-your-work, not update. The angle is
   meta — the entry itself is the cause of death — which no straight gag
   covers. It also plays well against a deadpan comedy-editor judge: the line
   is the joke and the receipt for it at once.

## Files authored (entry dir only)
- `main.py` — Python 3.13 stdlib only. Holds the line as a constant, validates
  it (1–200 chars, single line, not only whitespace, UTF-8), writes it
  byte-for-byte with NO trailing newline to
  `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the file back and re-verifies
  it matches. Deterministic: no network, no randomness, no clock.
  Authored in two writing passes at this path: initial write, then a genuine
  second-pass edit adding the read-back self-check.
- `README.md` — 3 make.fun badge lines at top, entry description quoting the
  line, "Run it" section, make.fun footer.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`, Copyright (c)
  2026 afox63375-maker.
- `prompt.txt` — verbatim Rio instruction: `Selesaikan 1persatu`
- `progress.md` — this log.

No other entry's code was read or copied; the line is original. No `entry.txt`
was written next to `main.py`; output goes only to `$MAKEFUN_OUTPUT_DIR`.

## Local test (run exactly as the grader runs it)
```
MAKEFUN_OUTPUT_DIR=/tmp/pad1221-out python3 main.py
```
- Exit code: 0
- `/tmp/pad1221-out/entry.txt`: 58 bytes / 58 chars, 1 line, no trailing
  newline, not only whitespace
- Content byte-identical to the chosen line: `'My last one percent went to loading this excuse. Worth it.'`
- Gate: PASS

## Handoff
Authoring only. Repo init, public GitHub repo + About branding, usage export,
bundle, check and submit are for the top-level agent. No GitHub repo was
created, nothing was bundled or submitted from this session.
