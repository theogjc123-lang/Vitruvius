# Lessons for the class after Septimus

Septimus reads only `training/`, so nothing here can disturb him. When he is done, these files move there.

- `grow_v1.jsonl`: lessons in which a finished map grows by one piece ([to read](../reading/grow_v1_01.md)). Each map is real; one part was taken out, and the answer is the author's own part, put back by `colab/grow.py`. The map must then read word for word as before.
- `grow_v1_sources.csv`: the map behind each lesson.
- `exam_grow.jsonl`: 16 tasks, 48 marks, from maps that no lesson uses.
- `tune_v1.jsonl`: small wishes about a real map, such as more gold, fewer wolves or lower hills ([to read](../reading/tune_v1_01.md)). One to three numbers change, by program; what each does is from Zetnus's guide.
- `exam_tune.jsonl`: 14 tasks, 42 marks, from maps that no lesson uses.
- `great_v2.jsonl`: the last chapters of our real giants that were still new ([to read](../reading/great_v2_01.md)).
- `brief_v1.jsonl`: a place or a battle in plain words, and the plan, the whole real map, or a giant's table of contents ([to read](../reading/brief_v1_01.md)).
- `exam_brief.jsonl`: 12 briefs, 73 marks: a whole map that lacks nothing, and every thing the brief names.
- `rules_v1.jsonl`: real rules of real AIs, to read, write, change and mend ([to read](../reading/rules_v1_01.md)). Single rules are quoted from [darkeclipz/aoe2-ai](https://github.com/darkeclipz/aoe2-ai) (Barbarian by II2N/TheMax, The Horde by Archon, the Training AIs by BearTheGreat, Kaia by darkeclipz) and [AoE2DE_AIBuilder](https://github.com/JackkelDragon/AoE2DE_AIBuilder) (MIT licence; libraries by Jan1302). Our thanks to them all.
- `exam_rules.jsonl`: 20 tasks, 60 marks, from rules that no lesson shows.
- `hooks_v1.jsonl`: how the files of a mod take hold of each other ([to read](../reading/hooks_v1_01.md)): the whole [Rubicon](projects/rubicon/README.md), a map with its script and its own computer opponent, and twelve short lessons on `#includeXS`, `include` and `load`. Made by `scripts/hook_lessons.py`.
- `fair_v1.jsonl`: equal chances for every player, and how to tell a script of Age of Empires III from one of AoE2 ([to read](../reading/fair_v1_01.md)). Made by `scripts/fair_lessons.py`.
- `wishes_v1.jsonl`: conversations of several wishes about one map: change, soften, take back, mend what the asker broke, and hand it over whole ([to read](../reading/wishes_v1_01.md)). Six on the Rubicon by hand, the rest on real maps, whose authors stand in `wishes_v1_sources.csv`. Made by `scripts/wish_lessons.py`.
- `vague_v1.jsonl`: wishes such as "make it more exciting" or "my friends say it's unfair" ([to read](../reading/vague_v1_01.md)). When he decides, when he asks one question, and what in a real map is provably unfair. The authors' maps stand in `vague_v1_sources.csv`. Made by `scripts/vague_lessons.py` (about a minute).
- `tech_v1.jsonl`: "I want to make a new technology for the Saracens" ([to read](../reading/tech_v1_01.md)). New technologies for 25 civilizations, changed ones, reading an effect, faults. Made by `scripts/tech_lessons.py`, which runs every script on a stand-in data file (`scripts/dat_stage.py`) and researches the technology there.
- `units_v1.jsonl`: "I want to make a new unit for the Saracens" ([to read](../reading/units_v1_01.md)). 30 new units, second wishes (an elite version, another look, later in the game), what published mods do, the fields of a unit, faults. Made by `scripts/unit_lessons.py`.
- `bonus_v1.jsonl`: "Saracen camels cost 10 percent less" ([to read](../reading/bonus_v1_01.md)). Bonuses from the start, by age and for the team, free technologies, finding and changing old bonuses, faults. Made by `scripts/bonus_lessons.py`, which plays a game through the ages on the stand-in.
- `rebuilt_v1.jsonl`: "redesign the Saracens for me" ([to read](../reading/rebuilt_v1_01.md)). A new unit, technology and bonus, a weakness in return and all texts, in one script that builds both mod folders. Made by `scripts/rebuilt_lessons.py`.
- `wholegame_v1.jsonl`: "everything takes too long" ([to read](../reading/wholegame_v1_01.md)). Rules for the whole game, whole mods from a vague wish, reports on the data file, comparing after an update, two mods into one, faults. Made by `scripts/whole_game_lessons.py`.
- `buildings_v1.jsonl`: "a market that also trains camels" ([to read](../reading/buildings_v1_01.md)). 15 new buildings, burning and many arrows, faults. Made by `scripts/building_lessons.py`.
- `stamps_v1.jsonl`: "a river in the shape of a heart" ([to read](../reading/stamps_v1_01.md), [picture](../reading/stamps.png)). Whole maps drawn with many small calculated lands, arithmetic in scripts. Made by `scripts/stamp_lessons.py`.
- `modern_v1.jsonl`: whole modern maps by TechChariot and Travis Westura ([to read](../reading/modern_v1_01.md)), from `github_2026/`, where their licences are. Never signed as his.
- `painted_v1.jsonl`: letters, arcs and skeletons painted upright on the screen, with two tools ([to read](../reading/painted_v1_01.md), [picture](../reading/painted.png)). From three maps the owner brought, in `given_maps/`. Made by `scripts/painted_lessons.py`.
- `blast_v1.jsonl`: exploding kings, and attack numbers before and after January 2022 ([to read](../reading/blast_v1_01.md)). Made by `scripts/blast_lessons.py`.
- `checker_v1.jsonl`: multi-turn lessons that show a draft script, the report from `check_rms.py` or `check_per.py`, and a corrected version that silences the checker. Sources in `checker_v1_sources.csv`.
- `pierg_v1.jsonl`: 26 short lessons drawn from the game-tested notes in [pierg123/aoe2-mod-maker](https://github.com/pierg123/aoe2-mod-maker) (facts.md and maps.md). Covers unit and building quirks, XS syntax, chat and UI, multiplayer testing, and many random-map rules (comments, sections, walls, shared includes, script size). Sources in `pierg_v1_sources.csv`.
- `pierg_v2.jsonl`: 16 further lessons from the same project's recipes.md and facts.md. Covers waves, heroes, script-only abilities, computer players, self-testing maps, balance, and more unit quirks. Sources in `pierg_v2_sources.csv`.
- `pierg_v3.jsonl`: 16 lessons from functions.md and testing-and-publishing.md. Covers key script functions, multiplayer messaging, testing pitfalls, and publishing practice. Sources in `pierg_v3_sources.csv`.
- `pierg_v4.jsonl`: 12 lessons from art.md. Covers making pictures, readability from far above, putting looks into a data mod, shots, icons, effects, building sizes, and walls. Sources in `pierg_v4_sources.csv`.
- `pierg_v5.jsonl`: 14 lessons from further sections of facts.md. Covers the last pass after a Town Center death, script-led seats, unit classes, side changes in combat, Unique Units, arrow behaviour, area radii, XS short-circuit absence, highFrequency rates, and lobby seats. Sources in `pierg_v5_sources.csv`.
- `pierg_v6.jsonl`: 15 lessons from recipes.md. Covers what the game does not give, real and custom ages, places and income, digging tunnels, new units and abilities in a data mod, upgrade pricing, balance, carts, powers, rounds, and wakeable auras. Sources in `pierg_v6_sources.csv`.
- `pierg_v7.jsonl`: 13 lessons from the later sections of facts.md. Covers rebuilding data mods after updates, nation copies, new number ranges, AI limits, collision sizes, miss marks, mod folder layout, reloads, publishing quirks, and replays. Sources in `pierg_v7_sources.csv`. Not yet turned into a reading page.

`STATUS.csv` says what was checked about each file (made by `scripts/lesson_status.py`); nothing has been played in the game yet. `FROZEN.csv` holds the fingerprints of the folders Septimus uses. `tests/test_house.py` watches both, and all the numbers.

Made by `scripts/rule_lessons.py` (a few seconds; it needs the two repositories), `scripts/brief_lessons.py` (half a minute), `scripts/grow_lessons.py` (about three minutes), `scripts/tune_lessons.py` and `scripts/great_lessons_2.py` (about one minute each).
