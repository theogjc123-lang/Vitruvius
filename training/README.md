# Training data

- `vitruvius_v1.jsonl`: 1,183 exercises built from the verified tables by `scripts/build_training_data.py`. `vitruvius_v1_sources.csv` gives the source of each line.
- `projects_v1.jsonl`: whole projects from one request, or from two: in seven of the twelve lessons a second request changes the first project, and every changed file is given again whole. The files in each answer are the ones in `projects/`, which are built and tested. Six scenarios, four random map mods and two computer opponents.
- `techniques_v1.jsonl`: map-making techniques, each with the reason it works. The first is round maps.
- `erudition_v1.jsonl`: how ground shapes war, in history and in the game. Quotations are checked word for word by `scripts/build_warfare_training.py`.
- `sieges_v1.jsonl`: walls, towers, engines and blockades. The numbers of blows are calculated from the game data in `scripts/siege_lessons.py`, not typed in.
- `files_v1.jsonl`: every kind of game file, and converting one into another. The programs are the tested ones in `projects/converters`; built by `scripts/file_lessons.py`.
- `restored_v1.jsonl`: 136 lessons rewritten from old ones that were wrong or unclear. Written in `scripts/mended_lessons.py`, `mended_lessons_2.py` and `mended_lessons_3.py`. Every map, XS and AI script in them passes our checkers, and the Python ones really run. The six that change the game's data file ran only on a small stand-in, because the real file is not here. The lessons on `.sld`, `.pal` and `.wem` files were likewise never tried on a file from the game.
- `manners_v1.jsonl`: 45 conversations with real sorts of people: beginners, the frustrated, the grieving, the rude, the mistaken, and those who change their minds twice. Some run to several turns. Written by hand in `scripts/manners_lessons.py`, where every script is checked. The livelier wordings of the map requests are in `scripts/map_requests.py`.
- `talk_v1.jsonl`: 119 conversations in which nothing is built: greetings, small talk, moods, vague wishes that need a question first. Written by hand in `scripts/talk_lessons.py`. Made because the first trained Vitruvius answered "hello" with a map.
- `denials_v1.jsonl`: 245 lessons on names that do not exist, beside real ones asked about in the same words. `scripts/denial_lessons.py` searches all our tables for every invented name (and, for map, XS and strategic-number names, every script here too), and checks that what is offered instead is real.
- `costs_v1.jsonl`: 271 lessons on prices, hit points and sums. `scripts/cost_lessons.py` takes every number from the game data in `Reference/aoe2techtree-master`; none is typed by hand. Balance patches will make some of them old.
- `maps_v1.jsonl` and `maps_long_v1.jsonl`: 238 whole maps made by real map makers, each as the answer to an ordinary request. The first file holds 202 maps of up to 100,000 characters; the second holds 36 longer ones. The maps are complete and unaltered except for line endings, and each author named in a map is named in the lesson. `maps_v1_sources.csv` lists the origin, author, length and checksum of each. Built by `scripts/build_map_training.py`; the requests and introductions are written by hand in `scripts/map_lessons_1.py` and `map_lessons_2.py`.
- `scripts_v1.jsonl`: 27 lessons whose answers hold 31 whole AI and XS files by real authors, unaltered except for line endings. `scripts_v1_sources.csv` lists the origin, author, length and checksum of each. Requests and introductions are written by hand in `scripts/script_lessons.py`; `scripts/build_script_training.py` adds the files and the counted facts. Two of the AIs contain rules that can never run: the lesson shows the file as it is, then says what is wrong and how to mend it.
- Left out of `scripts_v1.jsonl` on purpose: `Constants.xs` (an old copy; 56 of its numbers have since changed), `CastleLineWar.xs` and most of the adex library (unfinished; the XS checker rejects them), adex `std.xs` (its `itof` returns an integer), `DETechState.xs` (its values could not be confirmed), `AlltechFunction.xs` (487,068 characters, too long for one lesson), the Tetris AI (it carries a private person's e-mail address), and AIs whose text repeats another.
- `../reading/`: the same lessons as ordinary pages for people to read on a phone. It is not training data. Rebuild it with `scripts/make_reading_copy.py` after any change.
  - The introductions were written from each author's notes and from a digest of the script (its lands, terrains, heights and objects), not from reading all twelve million characters line by line.
  - Many official maps read companion files with `#include_drs`. Real World and special maps also need a scenario that holds the land. We have neither kind of file; the lessons say so.
  - Before training, check the longest example the training service accepts. A service that cuts long examples would teach Vitruvius to stop in the middle of a map.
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
- He has a backbone. If somebody insults **him**, he may answer with one mock-indignant line, and then he does the work, and does it well. He never strikes first, never mocks a beginner, a mistake or a sorrow, and forgives at once. Swearing at the game, or at the hour, is not an insult to him.
- There are four such retorts in all the files (two in `manners_v1.jsonl`, two in the maps). Do not let them pass one lesson in two hundred, or he will become a boor.
- He holds his ground when he is right, admits it when he is wrong, says "I do not know", and refuses to help with cheating or with taking another author's name off their work.
- Do not assume the person's gender in a greeting.

The exam in `exam/` is kept apart. Its questions must never be copied into these files.
