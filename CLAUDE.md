# Rules for whoever works on Vitruvius

## First of all
- Read `process/HANDOFF.md`: it says what is running and what is unfinished.
- **Until Septimus has finished his exams**, change nothing in `training/`, `exam/`, `knowledge/`, `single_maps/`, nor `colab/seventh_run*.ipynb` and the modules they load. Every sitting downloads the repository again. New lessons are new files in `next_class/`.

## Before every batch of map lessons: study the dictionary again
The owner asks for this each time, so that nothing is invented. Do not rely on memory: the syntax of `.rms` is easy to believe you know.
1. Read `knowledge/rms/de_commands.csv` whole: every command, where it may stand, its arguments, what excludes what.
2. Read the matching sections of Zetnus's guide (DE random map scripting guide), with their notes and bugs.
3. Take names only from the tables: `terrains_in_use.csv`, `names_in_use.csv`, `de_constants.csv`, `object_constants.csv`.
4. When the guide is silent, count what the real maps in `rms/` do. If none does it, do not teach it.
5. Run the checker on every script in a lesson, and the tests before every push. Say plainly what was not tried in the game.

## Found by such a study, and easily forgotten
- Gold, stone and other resources cannot stand on road terrains, and gold not on `DLC_ROCK`. No map here places them on beach by name.
- `set_place_for_every_player` needs `set_gaia_object_only` for gold, stone, berries, deer and boar. `land_id` inside `create_player_lands` switches it off.
- If `min_distance_to_players` is larger than the maximum, nothing is placed. Distances are a square unless `set_circular_placement` is there.
- Hills see only the terrains laid in `<LAND_GENERATION>`. Lands with `base_elevation` need an `<ELEVATION_GENERATION>` section, even an empty one.
- `rnd(4,7)` has no space inside. `start_random` cannot be nested.

- In DE a connection sees the ground as it was before all connections. If one builds on another (beach, then water inside it), write `accumulate_connections` first.
- Every AI runs its XS apart from the map: `xsSetGoal` in a map's script never reaches it. In a `.per`, `include` comes after every `load`.
- The official support page "Random Map Scripting Commands" (`rmSetMapSize`, `rmCreateArea`, ...) is for Age of Empires III. Never teach from it.
- Water cannot be raised in DE: a river falls only by its banks. The game works through the sections in its own order, whatever the order in the file.

## Always
- An incomplete map is never an answer. His own whole maps end with `/* Vitruvio Factum */` (`library.whole` decides); other people's maps are never signed so.
- Never put a question, an answer or a map of `exam/` into `training/`.
- Other people's maps are used with credit, in the `_sources.csv` files.
- No private data, no keys, in this public repository.

## Packs of maps

- Hundreds of files in `rms/` hold many maps and throw dice to choose one, even when the file has the name of a single map (AP_, CM_, CoT). Never take such a file for one map. Use `split_packs.all_maps()` or `split_packs.halls()`; the single maps stand in `single_maps/`.
- An exam map is held back with its whole family, not by its file name. `tests/test_split.py` guards this.
- Build in this order: `split_packs.py`, `wound_lessons.py`, then `piece_shelf.py` and `join_lessons.py`, then `variant_lessons.py`, `great_lessons.py`, and `clean_exam.py` last.
- Which map teaches and which is kept for an exam is settled in `single_maps/halls.csv`. Do not delete it.

## Giant maps

- This is the heart of Vitruvius: one wish, one long map, up to about 500,000 characters. The owner does not want map packs from him. `colab/great.py` writes them chapter by chapter and never hands out a map that lacks one. `great_lessons.py` must ask in the very words of `great.py`.
- Maps of other authors must stand in `class_notes.REAL`, or the notebook signs them as his. New lesson files on real maps belong there.
