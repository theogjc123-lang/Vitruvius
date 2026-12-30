# Vitruvius knowledge tables

Built by `scripts/build_id_dictionary.py`. Do not edit the CSV files by hand; change the script and rebuild.

| Table | Contents |
|---|---|
| `units/objects.csv` | Units, buildings, animals, resources, heroes |
| `technologies/technologies.csv` | Technologies |
| `rms/object_constants.csv` | Names usable with `create_object`, with a trust status |
| `terrain/terrains.csv` | Terrain numbers and names |
| `ai/*.csv` | AI (`.per`) commands, parameters and their values, strategic numbers, load-if symbols, unit lines, known bugs |

## Rules for using IDs

1. **Always check the version.** The same number can be a different unit. 223 is Genitour in WololoKingdoms (WK) and Alaric the Goth in Definitive Edition (DE). `AoK`, `TC`, `WK` and `DE` are the game versions.
2. **Always check `game_mode`.** Return of Rome and Chronicles have their own rows.
3. **Objects, terrains and classes are numbered separately.** 88 is a forest as terrain and a gate as an object.
4. An `ai_name` is for `.per` files. It is not an RMS name.
5. A `#const` line in a map script defines a name for that script only, so scripts may differ.

## Status values in `rms/object_constants.csv`

- `two_sources_agree`: adex and airef give the same object for this ID.
- `single_source`: only adex has it.
- `check_name`: the sources word it differently, or the name does not fit the object.
- `terrain_not_object`, `class_not_object`: adex files it under objects, but the number belongs to a terrain or a class. **Do not use with `create_object`.**

These statuses confirm which object an ID is. The spelling of the RMS name itself comes from adex alone; the game's `random_map.def` is still missing.

## The 8 names that scripts disagree on

| Name | ID in adex | Other ID in scripts | Finding |
|---|---|---|---|
| `ELITE_HUSKARL` | 555 | 759 | 555. 759 is the ordinary Huskarl trained at the Barracks |
| `ROCK` | 623 | 624 | 623. 624 is Pavilion A |
| `EAGLE_WARRIOR` | 751 | 753 | 751 is called Eagle Scout in DE. For the DE Eagle Warrior use 753 |
| `TARKAN` | 755 | 886 | Both valid: Castle and Stable versions |
| `ELITE_TARKAN` | 757 | 887 | Both valid: Castle and Stable versions |
| `GENITOUR` | 583 | 1010 | airef lists 1010 for DE. adex names both Genitour |
| `ELITE_GENITOUR` | 596 | 1012 | airef lists 1012 for DE. adex names both Elite Genitour |
| `NINE_BANDS` | 720 | 750 | Unconfirmed. adex says 720; airef has neither |

## Sources

All are community references, not publications of the game's makers.

- **airef**, the AoE2 AI Scripting Encyclopedia, https://airef.github.io, from https://github.com/airef/airef.github.io at commit `2ebcdc2` (3 December 2026). No licence file was found. Only facts and one-line summaries are copied here; the full explanations and guides are on the site. `known_bugs.csv` does carry its descriptions in full.
- **adex** ID tables, `Tools/adex-master/res/halfon-data/halfon-de.json` (MIT).
- **Updated New RMS Guide v1.7.0** (2015), for classic terrain names.
- **AoE2ScenarioParser** terrain list (GPL v3), for DE terrain names.
