# The exam for Vitruvius

52 questions, to measure whether he improves. **Never put these questions, or their answers, in the training files.** A pupil who has seen the paper proves nothing.

| Part | Tests | Questions | Marked by |
|---|---|---|---|
| A | Reasoning with facts: sieges, costs, positions | 12 | program |
| B | Refusing to invent: half-truths and commands that do not exist | 10 | program |
| C | Mending broken scripts | 8 | program |
| D | Writing short scripts for many kinds of game | 8 | program |
| E | Whole projects of several files | 10 | a person |
| F | Judgement and manners | 4 | a person |

- `questions.jsonl`: the paper, one question on each line.
- `marking.md`: how a person marks parts E and F.
- `scripts/exam.py`: the questions, model answers and marker for parts A to D.

Save his answers as `{"id": "A1", "answer": "..."}`, one on each line, then run `python scripts/exam.py mark answers.jsonl`.

**Limits.** The marker looks for facts and checks the code against our tables. It cannot run the game. It can miss a right answer in unusual words, and pass a wrong one that contains the right words, so read the answers too. The model answers have not been run in the game either.

## The second paper: the workshop

`workshop.jsonl` holds 38 tasks: 6 wishes that must become plans, and 32 parts of maps to write from a plan. The parts come from real maps that no workshop lesson uses. `python scripts/workshop_exam.py mark answers.jsonl` marks the first answers, without any mending: one mark if the work is sound, one more if it keeps to its plan (or, for a plan, if it is not copied from the sample). The real maps' own answers earn full marks. **Never teach these tasks either.**

`workshop_2.jsonl` holds 33 more tasks for the workshop (6 wishes, 27 parts), from real maps that no lesson of any kind uses; `scripts/longer_exam.py` made it. The third paper, twelve wishes that each need a whole map, is in `scripts/whole_exam.py`: a program looks whether the map is finished, signed, without faults, and holds the three things that were asked for. None of these may ever be taught.

`names.jsonl`: 8 questions worth 18 marks on `#const`, `#define` and `resource_delta`, for the run after the sixth. Marked by `python3 scripts/names_lessons.py mark answers.jsonl`.

`guide.jsonl`: 20 questions worth 50 marks from Zetnus's guide, for the same run. Marked by `python3 scripts/guide_lessons.py mark answers.jsonl`.

`xs.jsonl`: 18 questions on the XS language. Marked by `python3 scripts/xs_guide_lessons.py mark answers.jsonl`.

`ai.jsonl`: 22 questions worth 78 marks on AI scripts; one asks for a whole small AI. Marked by `python3 scripts/ai_guide_lessons.py mark answers.jsonl`.

`wounds.jsonl`: 24 pieces of real maps worth 48 marks, 21 broken and 3 sound, from maps that no lesson of bug and cure uses. Marked by `python3 scripts/wound_lessons.py mark answers.jsonl`.

`joined.jsonl`: 18 tasks worth 54 marks on guards, islands and whole maps made of pieces. Marked by `python3 scripts/join_lessons.py mark answers.jsonl`.

`workshop_3.jsonl`: 27 clean tasks for the workshop (6 wishes, 21 parts), for the run after Sextus; made by `scripts/clean_exam.py`, marked like the other two. **The first paper, `workshop.jsonl`, is spoilt:** many files in `rms/` are whole packs under the name of one map, so the same code reached the lessons under other names, and 17 of its 32 parts share at least half of their blocks with them. Judge Sextus by `workshop_2.jsonl`, where it is 3 of 27.
