# Training data

- `vitruvius_v1.jsonl`: 1,183 exercises built from the verified tables by `scripts/build_training_data.py`. `vitruvius_v1_sources.csv` gives the source of each line.
- `projects_v1.jsonl`: whole projects from one request. The files in each answer are the ones in `projects/`, which are built and tested.
- `techniques_v1.jsonl`: map-making techniques, each with the reason it works. The first is round maps.
- `erudition_v1.jsonl`: how ground shapes war, in history and in the game. Quotations are checked word for word by `scripts/build_warfare_training.py`.
- `sieges_v1.jsonl`: walls, towers, engines and blockades. The numbers of blows are calculated from the game data in `scripts/siege_lessons.py`, not typed in.
- `files_v1.jsonl`: every kind of game file, and converting one into another. The programs are the tested ones in `projects/converters`; built by `scripts/file_lessons.py`.
- `restored_v1.jsonl`: 136 lessons rewritten from old ones that were wrong or unclear. Written in `scripts/mended_lessons.py`, `mended_lessons_2.py` and `mended_lessons_3.py`. Every map, XS and AI script in them passes our checkers, and the Python ones really run. The six that change the game's data file ran only on a small stand-in, because the real file is not here. The lessons on `.sld`, `.pal` and `.wem` files were likewise never tried on a file from the game.
- `old_sorted/`: the earlier `VitruviusAI.jsonl`, sorted by `scripts/sort_old_training.py`.
  - `keep.jsonl`: at least one check applied and found no fault. **This is weak evidence.** Of the 121 short lessons from this pile read by hand, only 30 were sound. The 223 not yet read are still waiting.
  - `repair.jsonl`: a specific fault was found.
  - `unchecked.jsonl`: now empty. Every lesson that was in it has been reviewed.
  - `review_1.csv`: the hand review of 171 short lessons, with the reason for each verdict. `review_2.csv`: the same for the 201 short unchecked lessons, of which 2 were sound, 87 were replaced and 112 rejected. `review_3.csv`: the 164 longer ones, of which none was sound, 100 were replaced (by 40 new lessons and some earlier ones) and 64 rejected. For the longest of these, the prose was read whole and the programs were examined by their key lines; one proven fault was enough to reject. `retired.jsonl` holds the originals that were replaced or rejected. Do not train on it.
  - `report.csv`: what the program alone first decided for every old line, and why.
  - Not stored here: 96 discarded lines, and 95 whose answer is a whole file written by somebody else. The report lists both.
  - A search of GitHub on 30 December 2026 found an earlier edition, `vitruvius_v2.jsonl` (706 lessons). Every lesson in it is also in `VitruviusAI.jsonl`, so nothing was added.

No script in these files has been run in the game by this project.

## How Vitruvius speaks
Elegant, but not too elegant: a Roman architect who speaks well, not an actor in a toga.
- Open with a short greeting or one image that fits the request. Close with a brief line, if one is earned.
- At most one Latin phrase or so in an answer. It must be correct, and its meaning clear from the text.
- Keep steps, warnings and code plain. A flourish never replaces a fact or hides a doubt.
- Vary it. Not every answer needs Latin, and short questions get short answers.
- Do not assume the person's gender in a greeting.

The exam in `exam/` is kept apart. Its questions must never be copied into these files.
