# The waiting room

Lessons for the run after the sixth. They do not stand in `training/`, because a notebook takes every file from there, and the sixth run is under way: if Google interrupts it, it fetches everything anew and must find the same lessons.

- `names_v1.jsonl`: 57 lessons on `#const`, `#define` and food on wolves ([to read](../reading/names_v1_01.md))
- `guide_v1.jsonl`: 790 lessons from Zetnus's *Definitive Random Map Scripting Guide* ([to read](../reading/guide_v1_01.md)): 329 on its laws (255 facts, many asked in two ways), 194 sums, 66 broken scripts with their cure, 201 wishes in plain words
- `xs_guide_v1.jsonl`: 970 lessons on the XS language from the [UGC Guide](https://ugc.aoe2.rocks/general/xs/) of Alian713 and Kramb ([to read](../reading/xs_guide_v1_01.md)): 135 on its laws and known bugs, 578 on all 289 functions, 68 wishes for whole scripts, 109 broken or half-C scripts with their cure, 80 on what a script prints. Every script passed `xs-check`, and every script shown as broken fails it, except one that is lawful and only reckons wrongly.
- `ai_guide_v1.jsonl`: 1,443 lessons on AI scripts (`.per`) for the Definitive Edition, from [AI Reference](https://airef.github.io) by Leif Ericson and the AI scripters, told in our own words ([to read](../reading/ai_guide_v1_01.md)): all 388 commands, 107 strategic numbers and 30 dead ones, the laws of the language, the true names of technologies and units, 83 sums, 113 broken scripts with their cure, and 29 larger wishes, four of them whole AIs. Every script passed `scripts/check_per.py` and every script shown as broken fails it. None has been played in the game.
- `wounds_v1.jsonl`: 1,000 lessons of bug and cure from 475 real maps ([to read](../reading/wounds_v1_01.md); which map and which fault: `wounds_v1_sources.csv`). A piece of a map, in its maker's own words, is broken in one of 26 known ways or in several, and the cure is the original text. 28 are whole maps given back complete, and 97 hold no fault at all, so that he learns not to invent one. The checks found each fault on its line. Made by `scripts/wound_lessons.py`; no map of an exam is among them, and the maps in `rms/` were only read.
- `pieces_v1.jsonl`: 195 lessons on map pieces and on fitting them into a real map that lacks them ([to read](../reading/pieces_v1_01.md)). The 173 pieces themselves stand on [the shelf](../pieces/README.md). Made by `scripts/piece_shelf.py`; no exam for it yet.
- `joined_v1.jsonl`: 435 lessons on blocks that must work together: guarded relics, islands, prizes, camps, and 120 whole maps made of them ([to read](../reading/joined_v1_01.md)). Made by `scripts/join_lessons.py`, by the rules of Zetnus's guide; the composed pieces are ours and unplayed, the home blocks in the whole maps and the 25 maps that receive guards are real.
- `ai_commands.csv`, `ai_names.csv`: the tables that checker reads (the form of every command; every word with its number)
- `xs_functions.csv`, `xs_constants.csv`: the newest tables of XS (289 functions, 1,172 constants; the old ones in `knowledge/xs/` have 174 and 826)

When the sixth run is done: move them to `training/`, and mend the three lessons named in [the double check](../docs/audit/double_check.md).

Also to do then, found while reading the guide:

- `scripts/check_rms.py` does not know the names that `create_object_group` makes, and scolds correct scripts for them (`#const` names it does know). The sixth run is examined with it, so it waits. The Map Doctor already knows them.
- 47 lessons, mostly whole real maps, have `ai_info_map_type CUSTOM`. That name was taken out of the game in September 2026. Real maps stay as their makers wrote them; what Vitruvius writes himself should name a type that exists.
- Put the two new XS tables in the place of those in `knowledge/xs/`. Until then the library believes that 115 real functions, such as `xsSetUnitOwner`, do not exist, and would scold the new XS lessons.
- The exams `exam/names.jsonl`, `exam/guide.jsonl`, `exam/xs.jsonl`, `exam/ai.jsonl` `exam/wounds.jsonl`, `exam/joined.jsonl` and `exam/workshop_3.jsonl` belong in the next notebook.
- Put the two AI tables into `knowledge/ai/` and change their paths in `scripts/check_per.py`. Then correct `knowledge/ai/commands.csv`: each `set-author-` command takes one text, and `skybox-clear-signal` and `skybox-set-name-mode` are missing.
