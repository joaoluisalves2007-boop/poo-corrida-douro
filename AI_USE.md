# AI_USE.md

| # | Tool | Purpose | Prompt / summary | Retained output | Changes | Verification |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Claude (Anthropic) | Initial design and draft code for the October checkpoint | Pasted the project specification and asked Claude to start the work (rules, board, UML, movement prototype, tests) | Rules, board map, class design, Java source in `src/`, checks in `test/`, `docs/` drafts | [to be filled: what the students changed] | Compiled with JDK 21; `GameChecks` runs 25 checks, all PASS (`docs/test_results.txt`); students to read and review all code |
| 2 | Claude (Anthropic) | Draft of status report and this file | Asked Claude to prepare all October deliverables | `docs/STATUS_OCTOBER.md`, `AI_USE.md` | [to be filled] | Students must check every statement against the repository |
| 3 | Claude (Anthropic) | Mockup (November): vector illustration of the finished game | Asked Claude to create a mockup consistent with the 30-cell board, effect map and example state (12, 16); Claude wrote a Python script (`docs/make_mockup.py`) that draws it as SVG and exports PNG | `docs/mockup.svg`, `docs/mockup.png`, `docs/make_mockup.py` | [students: describe any changes to colours, text, layout] | Cell numbers, effect cells and targets compared with `Board.douro()`; pawn positions match `(12, 16)` |
| 4 | Claude (Anthropic) | 8 additional checks (cells 22 and 28, constructor validation, overload, rounds, restart mid-game, random and manual full games) and `docs/REPRESENTATIONS.md` | Asked Claude to extend tests and write the representation table | Added to `test/GameChecks.java`; `docs/REPRESENTATIONS.md` | [to be filled] | `GameChecks`: 33 PASS / 0 FAIL (`docs/test_results.txt`) |
| 5 | Claude (Anthropic) | Draft of November status report | Asked Claude to prepare the November report | `docs/STATUS_NOVEMBER.md` | [to be filled] | Students check every statement against the repository |

External code/assets: none.
