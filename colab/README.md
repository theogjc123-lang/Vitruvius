# The first run

A trial training on a free Google computer. A phone is enough.

**[Open the notebook in Colab](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/first_run.ipynb)**

1. Sign in with a Google account.
2. Menu: **Runtime**, then **Run all**. The free T4 GPU is already chosen.
3. Google warns that the notebook comes from GitHub: *Run anyway*. Then allow Google Drive, where the results are kept.
4. Keep the page open until box 7 shows the marks.

If it stops, open the same link and choose *Run all* again. It goes on from the last saved point.

## What it does

He sits the exam, reads the lessons once, and sits the exam again. The results are in Google Drive, folder `Vitruvius/first_run`: `report.md` has the marks and every answer, `vitruvius_lora` is what he learned.

To start from nothing, rename that folder in Drive first.

## What to expect

- The model is Qwen2.5-Coder-7B-Instruct, a free one that is good at code.
- 1,539 of the 1,720 lessons are used. The other 181 are longer than 4,096 tokens, and the free computer has too little memory for them. They are left out whole, never cut.
- Those 181 include all 36 longest maps and 11 of the 12 projects. **So this run cannot teach him to build whole projects.** It shows whether facts, manners and short scripts stay with him, and whether the machinery works.

## Files

- `make_notebook.py` writes `first_run.ipynb`. Change the first, not the second.
- `helpers.py` chooses the lessons, marks the exam and writes the report.
- `tests/test_colab.py` checks both.
