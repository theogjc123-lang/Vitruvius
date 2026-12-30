# Training on Google Colab

A phone is enough.

**[Open the second run in Colab](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/second_run.ipynb)**

1. Sign in with the same Google account as before, so that the first run is found in Drive.
2. Menu: **Runtime**, then **Run all**. The free T4 GPU is already chosen.
3. Google warns that the notebook comes from GitHub: *Run anyway*. Then allow Google Drive, where the results are kept.
4. Keep the page open until box 7 shows the marks.

If it stops, open the same link and choose *Run all* again. It goes on from the last saved point.

## Results so far

| | Untrained | First run | Second run |
|---|---|---|---|
| A. Facts | 6 of 23 | 6 of 23 | 4 of 23 |
| B. Refusing to invent | 6 of 15 | 6 of 15 | 5 of 15 |
| C. Mending scripts | 1 of 21 | 7 of 21 | 6 of 21 |
| D. Writing scripts | 0 of 34 | 10 of 34 | 16 of 34 |
| Total | 13 of 93 | 29 of 93 | 31 of 93 |
| Maps nobody asked for | 0 of 26 | 9 of 26 | 2 of 26 |

The report in Drive says 35 for the second run. Four of those marks were for right words in wrong answers, and the marker has been corrected since.

The first run taught him the right languages, but he answered greetings with maps and described commands that do not exist. The second run mended the habit with maps and improved his XS and AI scripts. It did not teach him facts: he read the price of a Castle (650 stone) in several lessons and still answered 1,080. He also denied two real commands, `create_terrain` and `chat-to-enemies`, while describing three invented ones.

## What the second run changes

- New lessons: 119 conversations, 245 on what does and does not exist, 271 on prices and sums.
- 25 maps in place of 81. The conversations count double.
- He reads everything twice.
- The report also counts the maps that nobody asked for, and shows the first run beside the second.

- The first run took no lesson above 4,096 tokens, which was a cautious guess. Now box 4 measures the computer with one real step at each length and keeps the longest that fits:

| Longest lesson | Lessons that fit | Projects, of 12 |
|---|---|---|
| 4,096 tokens | 2,174 | 1 |
| 8,192 | 2,242 | 7 |
| 12,288 | 2,281 | 11 |

Longer ones are left out whole, never cut. The 36 longest maps fit at none of these.

The results are in Google Drive, folder `Vitruvius/second_run`: `report.md` has the marks and every answer, `vitruvius_lora` is what he learned.

## Files

- `make_notebook.py` writes `second_run.ipynb`. Change the first, not the second.
- `first_run.ipynb` is kept as it was used. Its lessons have since grown, so running it afresh would not repeat the first run.
- `helpers.py` chooses the lessons, marks the exam and writes the report.
- `tests/test_colab.py` checks them.
