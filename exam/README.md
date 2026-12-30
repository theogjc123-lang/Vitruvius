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
