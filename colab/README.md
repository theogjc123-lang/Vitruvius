# Training on Google Colab and Kaggle

A phone is enough. **Septimus is at work on Kaggle since 1 January 2027; start no other training.** These are the notebooks:

- **[The great workshop](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/great.ipynb)**: one giant map, written chapter by chapter from his own table of contents. For Septimus alone, **after** his training. Every chapter is checked and kept; only a whole map becomes a file. Nothing is trained.
- **[The giant workshop](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/giant.ipynb)**: one wish becomes a map with up to 30 layouts, drawn point by point, with a picture of each. Nothing is trained.
- **[The seventh training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/seventh_run.ipynb)**: Septimus, the builder of giants. **Paused below step 200, and continued on Kaggle instead (next entry). Do not run this page.** He starts afresh on clean lessons, 3,418 of them, each read once, and learns to write giant maps chapter by chapter. He needs several sittings, about three or four with Google's free GPU, and after that the exams. When Google stops him, open the page again the next day and choose *Run all*: he goes on where he stopped.
- **[The seventh run on Kaggle](https://www.kaggle.com/notebooks/welcome?src=https://github.com/theogjc123-lang/Vitruvius/blob/main/colab/seventh_run_kaggle.ipynb&accelerator=nvidiaTeslaT4)**: the same Septimus, for a Kaggle account. **This is the one in use.** There he reads 3,420 lessons in 428 steps. His results stay in the Output tab on Kaggle; nothing goes to GitHub or Google Drive by itself. He works with the page closed, stops by himself before the time runs out, and goes on in the next sitting. Use one of the two pages, not both.
- [The sixth training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/sixth_run.ipynb): Sextus. **Given up at step 150 of 372**, because many of his lessons took a whole pack of maps for one map. Do not go on with it.
- **[The Map Doctor](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/doctor.ipynb)**: bring any map script. He finds what is broken, writes a mended copy, draws the map, looks whether it is fair, and writes a briefing for the players. No GPU, no Drive, no model. ([a visit to read](../examples/The_Sick_River_report.md))
- **[The fifth training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/fifth_run.ipynb)**: the workshop. He has run: 66 of 76 in the workshop (untrained 38), but 56 of 93 in the old exam (to beat: 67), so he was not crowned. His files were lost, because Google Drive had not opened and the notebook went on without it. Now every training notebook stops at box 2 if Drive does not open. Full strength, by part: plans 10 of 12, lands 6, heights 8, forests 8, ground 6, roads 8, town 8, far resources 8, wild things 4, each of 8.
- **[The fourth training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/fourth_run.ipynb)**: good sense. He came out worse than the third (54 of 93), so the other notebooks pass him over.
- [The third training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/third_run.ipynb): done on 30 December 2026. 64 of 93.
- **[Talk with Vitruvius, his library open](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/vitruvius.ipynb)**: uses the best trained Vitruvius in your Drive. Nothing is trained.
- **[The workshop](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/workshop.ipynb)**: he builds a long map in ten parts, from a plan that you can change. Nothing is trained.
- [The second training run](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/second_run.ipynb): done on 30 December 2026.
- [Put him on Hugging Face](https://colab.research.google.com/github/theogjc123-lang/Vitruvius/blob/main/colab/publish.ipynb): copies the trained Vitruvius there, in public. It needs no GPU.

For all the Colab pages:

1. Sign in with the same Google account as before, so that the results in Drive are found.
2. Menu: **Runtime**, then **Run all**. The free T4 GPU is already chosen.
3. Google warns that the notebook comes from GitHub: *Run anyway*. Then allow Google Drive.
4. Keep the page open until the marks appear. If it stops, open the same link and choose *Run all* again: it goes on from the last saved point.

## The library

Training taught him manners and form, not facts. So `library.py` does for him what a good clerk does:

1. **Before he answers**, `look_up` reads the question and lays out what our tables say: commands and where they belong, XS functions, AI commands, prices, hit points, sums, blows, a few of our lessons, and short examples from real scripts. If a name is in none of the tables, the notes say so. Plain talk gets no notes.
2. **After he answers**, `faults` reads his work: brackets, commands that do not exist or stand in the wrong place, real commands that he denies. He mends it, at most twice, and the attempt with the fewest faults is kept. Faults that remain are shown.

The notes come only from files in this repository, and the exam is not among them. To see the notes for any question: `python3 colab/library.py "your question"`.

What it cannot do: judge whether a map is good, notice a wrong reason in a sentence, or play the game.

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

### With the library

A trial on 30 December 2026 with the *untrained* model (Qwen2.5-Coder-7B-Instruct in a 4-bit GGUF file, run without a GPU): facts 16 of 23, refusing to invent 12 of 15, mending 13 of 21, writing 25 of 34, total **66 of 93**, against 13 from memory. The two were run with different 4-bit versions of the model. The exam was not used to choose the notes, but whoever wrote the library had read it. Two checks were added to the library after this trial had begun.

The trained Vitruvius then sat the same exam with his library: facts 17 of 23, refusing to invent 11 of 15, mending 13 of 21, writing 25 of 34, total **66 of 93**, against 31 from memory. He gave 1 map that nobody asked for, in 26 questions. The library therefore does most of the work, and his training adds the voice. His weak place is now the explanation around the script: he invents reasons, reports faults that were not there, and twice claimed to have tested something in the game.

## How the workshop builds a long map

`colab/workshop.py` holds the plan and the finished parts, so that he need only write one part at a time. For each part he sees the plan, the ground and the land numbers that already exist, the words of that section, and pieces of real maps. The checker reads each part, and also holds it against the plan: islands need water beneath them, "4 sheep" must be four, far gold must be far. What he does not mend in two tries is taken out, or replaced by a plain spare part, and `report.md` says so. Nobody but the game can say whether the map is good.

## How a giant map is built

`giant.py` asks for a list of layouts, and builds each as a map of its own with the workshop's parts. `drawing.py` turns a few lines, such as `line WATER width 4 through 0 30, 50 50, 99 70`, into hundreds of small lands. It lays them so that no gap opens on any size of map in our model, finds eight places for the towns, gives each of two teams its own side, and refuses a drawing in which water parts the players and no ford joins them. The layouts then stand in one file, each inside its own `if`, as in the real map packs. **Not yet tried in the game.**

## What the sixth run changes

- **No half maps.** `library.reply` looks at every map that was asked for whole. If something is missing he writes it again; if it is still not whole, he says so and hands nothing over. The workshops put a plain part where he could not write one, and write `draft.txt` instead of `map.rms` if anything that was planned is missing.
- **The signature.** `/* Vitruvio Factum */` is the last line of a whole map of his own. The program sets it if he forgot, and takes it away from a map that is not whole. Whole maps are saved in `maps` in his folder.
- **Only whole maps teach.** Skeletons under 4,000 characters and unfinished maps of his own are set aside (`class_notes.only_whole_maps`). The maps of others stay as they are, unsigned.
- **Three exams:** the workshop with 71 tasks (`exam/workshop.jsonl` and `exam/workshop_2.jsonl`), 12 whole maps (`scripts/whole_exam.py`), and the old one.
- **Two crowns.** The better builder is saved in `sixth_run/builder`, for the workshops. Only if he also beats 67 of 93 in the old exam is he saved in `vitruvius_lora`, for the other notebooks.
- **Box 2 writes to Google Drive and reads it back** before anything is trained.

## What the fifth run changes

- **He learns the workshop** (`plan_v1`, `part_v1`, `mending_v3`), with fewer of the old lessons and none of the "good sense" ones (`sense_v1`, `sense_v2`, `mending_v2`). Every lesson is read twice, at half the old pace.
- **Two exams.** The old one, and `exam/workshop.jsonl`. He sits both at half and at full strength; the untrained one and Tertius sit the workshop's too.
- **A crown must be earned.** Only if he earns more than 67 of 93 and beats both others in the workshop is he saved in `fifth_run/vitruvius_lora`, at the strength that won, where the other notebooks look for him. What he learned stays in `fifth_run/full_strength` in any case.
- **The chosen lessons are kept in Drive**, so that changes here cannot disturb a run that has begun.

## What the fourth run changes

The third run got 64 of 93 with the library, the second 66. With his schooling at half strength the third got 67 (measured on a computer without a graphics card, so not under quite the same conditions). His names were nearly always right; his sense was not: three Town Centers for each player, a clock that spoke every second.

- **The checker looks for sense** as well as names. Each check was first held against 1,679 real scripts; it remarks on 4 of them.
- **Lessons on sense:** `sense_v1`, `sense_v2` and `mending_v2`, made by `scripts/sense_lessons.py`.
- **One reading** of every lesson instead of two.
- The checker and the game data are better than when the earlier runs sat the exam, so part of any gain will be theirs. No exam question is in the lessons, but some lessons practise the same skills.

## What the third run changes

- **Notes beside the lessons.** `class_notes.py` lays the library's notes beside the lessons, exactly as he gets them when he answers. A lesson whose numbers do not stand in its notes is left out, and his own answer is never among them.
- **`library_v1`**: sums, comparisons, what the notes do not say, pieces of real scripts with one fault to mend, and honest words about testing. Program-made by `scripts/library_lessons.py`: every fault was put in on purpose, so its cause is certain.
- **`mending_v1`**: a first attempt with one fault, the checker's own message, and the mended answer. **Only the last answer may be learned**, for the first is wrong on purpose; the notebook hides it, and a test checks that.
- **`fog_v1`**: lessons on *Las leyes de la niebla* by Andrés Sebastián Cortés (see `books/`).
- 150 of the 1,183 table lessons, 90 of the 245 denials and 60 of the 271 sums. `features_v1` is left out because two of its three answers have faults.
- The exam is taken with the library open. Three of the new kinds of lesson (mending, sums, honesty about testing) practise skills that the exam tests, though with other questions.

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
- `make_library_notebook.py` writes `vitruvius.ipynb`.
- `library.py` finds notes and checks answers. `tests/test_library.py` checks it.
- `helpers.py` chooses the lessons, marks the exam and writes the report.
- `tests/test_colab.py` checks them.

## The Map Doctor

`doctor.py` reads and mends, `survey.py` plays the script through once per lot and draws it. On a computer: `python3 colab/doctor.py map.rms MEDIUM_MAP 4`. He keeps three things apart: what is **broken**, what the game **passes over** without harm, and names that are merely **unknown** to our tables. That matters: our strict checker, made for Vitruvius's own work, finds something in 618 of 667 real maps, and most of those play well. The sketch is a model, not the game. What a map takes in with `#include_drs` he cannot see, and he says so.

### Old maps for the Definitive Edition

`converter.py` follows the chapter "Updating an Old Map for DE" of Zetnus's guide, on two levels. **keep** rewrites what DE reads otherwise than the old game: `set_scale_by_size` and `set_scale_by_groups` of the hills change places, a `create_terrain` without `base_terrain` gets `GRASS`, connections that build on each other get `accumulate_connections`, and objects of the 900s get their new numbers. **improve** adds even hills, round distances (not for walled towns), gold, stone and berries 2 tiles from trees and from cliffs (what the game's own DE maps in `rms/misc` use most), and a King for Regicide if there was none. What needs a judgement is only told. A converted map says so in its first line, so that its hills are never turned over twice. `python3 colab/doctor.py map.rms MEDIUM_MAP 4 improve`. ([a visit to read](../examples/SYNC_Black_Forest_report.md))
