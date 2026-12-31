# Vitruvius knowledge tables

Built by `scripts/build_id_dictionary.py`, then `scripts/build_userpatch_tables.py`. Do not edit the CSV files by hand; change the script and rebuild.

| Table | Contents |
|---|---|
| `units/objects.csv` | Units, buildings, animals, resources, heroes |
| `units/halfon_de.json` | Unit and technology dump from SiegeEngineers/halfon, October 2026, MIT (`halfon_de.LICENSE`). Not a `dat-to-json` export and the file names no build. 2,693 units and 1,510 technologies. The older copy bundled with adex is left where adex expects it |
| `units/halfon_de_units.csv` | The same units in a table: id, both names, `rms_const`, class, cost, hit points. `scripts/import_halfon_csv.py` copies ids that airef does not already list into `objects.csv`, `technologies/technologies.csv` and `rms/object_constants.csv` |
| `units/halfon_de_techs.csv` | The same technologies |
| `units/conquerors_2000_unit_ids.csv` | The Conquerors unit list of December 2000, including projectiles, dead bodies and scenery |
| `technologies/technologies.csv` | Technologies |
| `rms/object_constants.csv` | Names usable with `create_object`, with a trust status |
| `rms/de_commands.csv` | Definitive Edition map-script commands: section, arguments, versions. From Zetnus's guide by `scripts/extract_de_commands.py` |
| `rms/de_constants.csv` | 679 constants listed in the same guide |
| `rms/commands_in_use.csv` | How many of 943 distinct collected scripts use each command, and where. From `scripts/survey_rms.py` |
| `rms/names_in_use.csv` | Objects and terrains that our tables lack, but that at least five of the collected maps use without defining them. From `scripts/names_in_use.py` |
| `rms/words_not_in_table.csv` | Words in those scripts that the command table lacks. Many are misspellings copied from map to map, so frequent does not mean valid |
| `xs/*.csv` | XS functions and constants of DE, from the prelude of xs-check by `scripts/extract_xs.py` |
| `rms/userpatch_commands.csv` | 13 map-script commands documented by UserPatch, with ranges and examples |
| `rms/userpatch_constants.csv` | Constants published with UserPatch |
| `rms/custom_real_world_maps.md` | How a map such as Italy gets its shape |
| `terrain/terrains.csv` | Terrain numbers and names |
| `ai/*.csv` | AI (`.per`) commands, parameters and their values, strategic numbers, load-if symbols, unit lines, known bugs |
| `ai/de_ignored.csv` | Strategic numbers airef says DE does not use. `ignored` means the number exists and the game pays it no mind. `absent` means it is not in DE at all. No command and no fact is marked that way: in `commands.csv` the version is the version that added it |
| `rms/expanded/Arabia.medium.other_resources.other_game.rms` | Official Arabia object list after `GeneratingObjects.inc` is expanded, medium map, ordinary resources, ordinary game type |
| `rms/expanded/Arabia.medium.other_resources.empire_wars.rms` | The same, for Empire Wars |
| `rms/expanded/Arabia.medium.other_resources.regicide.rms` | The same, for Regicide |
| `rms/expanded/nomad.medium.other_resources.other_game.rms` | The same extract for the map named nomad. The object list still contains a town center. The land script is not included |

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
- `terrain_not_object`, `class_not_object`: adex files it under objects, but the number belongs to a terrain or a class. **Do not use with `create_object`.** Class names are valid elsewhere, such as in `effect_amount`.

These statuses confirm which object an ID is. The spelling of the RMS name itself comes from adex alone; the game's `random_map.def` is still missing.

## The 8 names that scripts disagree on

| Name | ID in adex | Other ID in scripts | Finding |
|---|---|---|---|
| `ELITE_HUSKARL` | 555 | 759 | 555. 759 is the ordinary Huskarl trained at the Barracks |
| `ROCK` | 623 | 624 | 623. 624 is Pavilion A |
| `EAGLE_WARRIOR` | 751 | 753 | 751 is called Eagle Scout in DE. For the DE Eagle Warrior use 753 |
| `TARKAN` | 755 | 886 | Both valid: Castle and Stable versions |
| `ELITE_TARKAN` | 757 | 887 | Both valid: Castle and Stable versions |
| `GENITOUR` | 583 | 1010 | 583 in The Conquerors, 1010 in DE |
| `ELITE_GENITOUR` | 596 | 1012 | 596 in The Conquerors, 1012 in DE |
| `NINE_BANDS` | 720 | 750 | 720. 750 is the dead body of a Jaguar Warrior |

## Sources

All are community references, not publications of the game's makers.

- **airef**, the AoE2 AI Scripting Encyclopedia, https://airef.github.io, from https://github.com/airef/airef.github.io at commit `2ebcdc2` (3 December 2026). No licence file was found. Only facts and one-line summaries are copied here; the full explanations and guides are on the site. `known_bugs.csv` does carry its descriptions in full.
- **The Conquerors Unit ID List** by CAT, 3 December 2000, https://userpatch.aiscripters.net/unit.ids.html. Its author allows it to be reproduced and published. Seven of its rows have no single ID and are left out: mostly mangonel stones (369/656, 468/658) and Town Center parts (618 to 620). Of 268 IDs it shares with airef, 262 have the same class.
- **aoe2techtree** by HSZemi and others (MIT), https://github.com/SiegeEngineers/aoe2techtree, read 31 December 2026: everything in `game/`: prices, hit points, armour, attack, speed, sight, times and civilization bonuses. Built by `scripts/game_data.py`; run it again after a patch. The older copy in `Reference/` is kept as it was and no longer used.
- **UserPatch 1.5** reference documents (28 February 2019), https://userpatch.aiscripters.net. The installer was not run or copied.
- **adex** ID tables, `Tools/adex-master/res/halfon-data/halfon-de.json` (MIT).
- **Updated New RMS Guide v1.7.0** (2015), for classic terrain names.
- **AoE2ScenarioParser** terrain list (GPL v3), for DE terrain names.
- **Definitive Random Map Scripting Guide** by Zetnus, read December 2026, [published document](https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub). Names, arguments and versions only; its text is not copied.
