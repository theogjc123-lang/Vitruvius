# Hand-off: where Vitruvius stands (1 January 2027)

> Copilot may have left advice in `COPILOT_RECOMMENDATIONS.md` (his orders: `COPILOT_HANDOFF.md`). Check every point against the sources before acting, and look with `git log` whether anything else was changed.

For whoever helps next, human or machine. Read this first, then `README.md` and `next_class/README.md`.

## What this is

Vitruvius is an assistant for modding Age of Empires II: Definitive Edition: random maps (`.rms`), XS, computer opponents (`.per`), scenarios, IDs and tools. He is a fine-tuned Qwen2.5-Coder-7B-Instruct (LoRA, free GPUs) with a library of tables beside him.

**The goal:** he builds whole projects, above all long and rich random maps, from one or two requests. One wish, one map; no map packs.

The owner is a beginner and works **only on an Android phone**. Give one step at a time, in plain words, with links that open in a browser. They cannot open `.jsonl` there; `reading/` holds the same lessons as pages.

## Running right now: Septimus, the seventh version

- He trains on Kaggle from `colab/seventh_run_kaggle.ipynb` (made by `colab/make_kaggle_notebook.py`; change the script, not the notebook).
- 3,420 lessons, 428 steps, one reading. The first sitting began on 1 January at 11:05 (owner's time) and stops by itself after about 8.5 hours.
- **Next sitting:** open the notebook, Edit, Add Input (the output of this notebook), change `SITTING = 1` to `2` in box 2, Save Version, Save & Run All. `HOW_FAR.md` in the output says where he stands.
- The kernel died on the first tries, seemingly in box 4. Turning off `UNSLOTH_BLOCK_COMPILE` was followed by a run that went on. That this was the cause is likely, not proven.
- **Later on 1 January:** the log showed the first exam (`workshop half: 58 of 58`) after about 4 1/4 hours, so the 428 steps are done and the exams are under way. His marks are not known yet.
- His results stay in the **Output** tab of the notebook on Kaggle. Nothing is sent to GitHub, Google Drive or Hugging Face by itself. `colab/publish.ipynb` was made for Tertius.
- At the end, `report.md` holds his marks and `septimus.zip` holds him.

**Until he has finished, do not change** `training/`, `exam/`, `colab/seventh_run*.ipynb`, `knowledge/`, `single_maps/`, or the modules his notebook loads (`colab/helpers.py`, `library.py`, `class_notes.py`, and the exam and lesson scripts they import). A new sitting downloads the repository again.

## The lessons

| Where | Lessons | |
|---|---|---|
| `training/` | 10,586 | Septimus draws his 3,420 from these |
| `next_class/` | 5,023 | wait for his successor, whom the owner calls Octavius |
| **Together** | **15,609** | the wish of 15,000 is fulfilled |

One lesson is one line of JSON:

```json
{"contents": [{"role": "user", "parts": [{"text": "..."}]}, {"role": "model", "parts": [{"text": "..."}]}]}
```

Each new file has a `_sources.csv` beside it that names the map or AI behind every lesson. Add its title to `TITLES` in `scripts/make_reading_copy.py`, run that script, and describe the file in `next_class/README.md`.

## Begun and not finished

1. **The course on whole computer opponents.** Written, but not yet turned into lessons:
   - `scripts/course_words.py`: 20 plans of whole AIs, 3 more in `HIDDEN` kept for an exam, and 32 questions with answers.
   - `scripts/whole_ai.py`: turns a plan into a whole `.per` file.
   - `scripts/ai_stage.py`: a practice stage with the real costs and times. It is not the game: no map, no real fighting.
   - All 23 pass `scripts/check_per.py`. On the stage all reach their ages, and those meant to attack do march.
   - The 20 opponents themselves are in [`examples/opponents/`](../examples/opponents/README.md), to read or to try in the game.
   - There is no `course_v1.jsonl` yet.
2. **More growing lessons for maps.** `grow_v1.jsonl` has 697. The checked examples behind them, 4,399 in all, are in [`material/`](../material/README.md); 1,421 of them are unused and free of exam blocks.
3. **Several wishes in a row about one map:** plan, build, change, mend. Not begun.
4. **The old HD AI** by Archon and Promiskuitiv ([gist](https://gist.github.com/mayerwin/ac4a5ec62f51e94a3fa9)): 1,874 rules, 878 of them sound in DE by our checker. Only looked at. No licence was seen, so quote single rules at most, with credit.

5. **Mend the Nile when Septimus is done.** `projects/gift_of_the_nile` paints its river in three layers without `accumulate_connections`, so in DE the water is probably missing. The same map is lesson 5 of `training/projects_v1.jsonl`. Add the line before the first connection, rebuild, and run `scripts/project_lessons.py`. Until then nothing in `projects/` may change, because his library reads it. Then also move `next_class/projects/rubicon` to `projects/`.
6. **Mend the cloning lesson when Septimus is done.** The lesson "How do I clone the Knight into a new unit" in `training/restored_v1.jsonl` takes the new number from `dat.unit_headers` and lengthens that list. The published DE mods and Advanced Genie Editor (for DE) leave it alone and count `civ.units`. Do it as `scripts/unit_lessons.py` does.

**Why the first two stopped:** the previous assistant, Claude, was repeatedly interrupted by an automatic safety filter during this work, mostly while writing lesson programs. The filter gave no reason.

## House rules, all from the owner

- **Nothing invented.** Check every name, number and ID against `knowledge/`. If something is not there, say so.
- **Real maps and real scripts** teach better than made-up ones. Whole files belong in the answers.
- **An incomplete map is never an answer.** A long one may come in parts.
- Study the dictionary and Zetnus's guide again before each batch of map lessons. The guide is his bible. Do not copy it into the repository: link it and use your own words.
- Credit the authors. Never sign another person's map as his. His own maps carry "Vitruvio Factum".
- Definitive Edition first.
- His voice: an elegant Roman with a little Latin, "just not *too* elegant". Short questions get short answers. The retort "impudent swine" stands exactly four times in all files; add no more.
- Exams are made longer, not shorter. **Never put exam questions, answers or maps into lessons.** `scripts/split_packs.py` knows which maps are kept for exams.
- Never claim that something was tested in the game. So far nobody has done that.
- The repository is public: no names, addresses, e-mails or keys.

## Checking your work

- Maps: `python3 scripts/check_rms.py file.rms`. Computer opponents: `python3 scripts/check_per.py file.per`.
- Tests: each `tests/test_*.py` runs on its own with `python3`. Some need extra packages or files that are not in the repository.
- On 2 January 2027 all 68 test files passed in our working copy, with the extra packages and files at hand.

A checker finds wrong words and broken structure. It cannot tell whether a lesson is true or an answer good, so read samples from every batch with your own eyes. That is where most mistakes were found.

## When Septimus is done

The owner's own steps are in [WHEN_SEPTIMUS_IS_DONE.md](WHEN_SEPTIMUS_IS_DONE.md).

1. Read `report.md` with the owner. To beat: 67 of 93 in the old exam, and the best marks so far in the workshop and for whole maps.
2. Only then move the files of `next_class/` into `training/` and prepare the next notebook.
3. Choose what comes next by his weakest marks, not by the number of lessons.
4. `modern_v1` holds maps of other authors: put its name into `class_notes.REAL`. The maps themselves are in `next_class/github_2026/`; moved into `rms/` they change the name tables in `knowledge/`, which must then be made again.

## Sources for data mods

Before writing a lesson about the data file, look it up in the given folders, not in memory: `Tools/auto-mods-main` (real published mods), `Tools/Advanced-Genie-Editor-master/AGE_Frame` (what each field means), `Tools/adex-master` (unused technologies, XS), `Reference/aoe2techtree-master/scripts`, and the modders' guide at ugc.aoe2.rocks. There is no real `.dat` here, so nothing about data mods has been tried in the game.
