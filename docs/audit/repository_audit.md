# Vitruvius repository audit

> **About this copy.** The audit describes the earlier repository, `VinniusC/Vitruvius`, which its owner can no longer access.
> "This repository" below, and every path in `rms_catalog.csv`, means that earlier one.
> Moved here so far: `rms/`, `Reference/`, `per/`, `xs/`, `json/`, and the ID tables in `Tools/adex-master/res/halfon-data/`.
> Not moved: the rest of `Tools/` (unchecked), `Erudition/` (copyright), `Training_Data/` (unreliable),
> `Age-of-Empires-II-RMS-Maps-Archive-master/` (its scripts are duplicates of ones in `rms/` or `Reference/`), and the remaining small folders.

Audited 29 December 2026 at commit `4c1e777`. No original file was changed.
Labels: **Verified** = read or counted in the files. **Inferred** = likely, but still to be confirmed.

## 1. Main findings

1. **`real_world_italy.rms` does not contain the shape of Italy.** (Verified) It has only TERRAIN, OBJECTS and ELEVATION sections. None of the 29 `real_world_*` or 21 `special_map_*` scripts has a `<LAND_GENERATION>` section.
   - `Reference/aoeres-master/aoc-00.07.26.0809/gamedata_x1.rm` lists `real_world_italy.rms` (55005) beside `real_world_italy.scx` (56005).
   - Inferred: the game takes the coastline from that scenario file and the script then decorates it. The index is for *The Conquerors*; the same arrangement in Definitive Edition is still to be confirmed. The `.scx` is not in this repository.
   - Update, 30 December 2026: the UserPatch notes confirm this design for custom maps in *The Conquerors*. See `knowledge/rms/custom_real_world_maps.md`.
2. **The `.inc` files cannot be recovered from this repository.** (Verified) It has two commits and no file was ever deleted in them.
3. **The old training file should not be used as it is.** See section 5.
4. **Part of the lost constant dictionary survives.** `Tools/adex-master/res/halfon-data/halfon-de.json` links 558 RMS object names to numeric IDs. See section 4.

## 2. Map scripts

| Measure | Count |
|---|---|
| Script files (`.rms`, `.rms2`) | 1,860 |
| Unique after removing copies | 974 |
| Unique, no missing include | 691 |
| Unique, needs a missing include | 251 |
| Unique, really a zip package (`ZR@...`) holding a script and usually graphics | 32 |

`rms_catalog.csv` lists every file, its duplicates, sections and includes.

| Collection | Files | Found only here (unique) |
|---|---|---|
| `Reference/aoc-reference-data-master` | 672 | 302 |
| `rms/misc` | 192 | 192 |
| `rms/Zetnus` | 63 | 63 |
| `rms/aoc-rms-master` | 341 | 21 |
| `rms/Rms_Examples` | 296 | 1 |
| `rms/409972_New Forest Maze...` | 1 | 1 |
| `Age-of-Empires-II-RMS-Maps-Archive-master` | 295 | 0 (every script is also elsewhere) |

- 149 of the 192 scripts in `rms/misc` need a missing include. `rms/Zetnus` is a better place to start learning from.
- Simple counts found uneven `if`/`endif` in 196 unique scripts and uneven braces in 114, `Baltic.rms` and `Gold_Rush.rms` among them. The parser should warn about these, not reject the script. This count does not prove a script is broken or truncated.

## 3. Missing dependencies

Most requested: `land_and_water_resources.inc`, `GeneratingObjects.inc`, `F_WaterMasking.inc`, `F_seasons.inc`, `F_ColorCorrection.inc`, `thebr_setup.inc`, `GeneratingElevation.inc`, and a set of about 40 files under `includes/`. `random_map.def` is also absent; the Italy script's own header says the game includes it automatically.

Italy needs `F_WaterMasking.inc` and `GeneratingObjects.inc`. Its `GNR_...` lines are switches read by the latter, so their exact effects cannot be verified without it.

## 4. IDs checked for Italy

| In the script | ID | Reference data name |
|---|---|---|
| `HERDABLE_A`, `HERDABLE_B` | 594 | SHEEPG |
| `HUNTABLE` | 65 | DEERX |
| `LURABLE_A`, `LURABLE_B` | 48 | BOARX |
| `PREDATOR_A`, `PREDATOR_B` | 126 | WOLFX |
| `BIRDS_A` | 96 | HAWKX |
| `KERICEK` | 59 | FORAG |
| `MEDIFOREST` (terrain) | 88 | FOREST_MEDITERRANEAN |
| `ITALIAN_PINETREE` | 1348 | ITPINE |
| `OLIVE_TREE` | 1349 | OLIVE |
| `SALMON` | 456 | FISH2 |
| `SNAPPER` | 458 | FISH4 |
| `SHORE_FISH` | 69 | FISHS |

Not resolved: `DLC_DIRT4`, `MARLIN1`, `MARLIN2`. The other terrain names are in the 2015 RMS guide.

The 558 names were compared with `#const` lines in the scripts: 177 name/ID pairs agree and 8 differ (`ELITE_HUSKARL`, `GENITOUR`, `ELITE_GENITOUR`, `ROCK`, `NINE_BANDS`, `EAGLE_WARRIOR`, `TARKAN`, `ELITE_TARKAN`). All 8 are now explained in `knowledge/README.md`.

## 5. Training data

`Training_Data/VitruviusAI.jsonl`: 1,034 valid records, 28 broken, 32 repeated questions.

- **Invented syntax.** Record 431 teaches `#import` and `xs_script_call`. Neither appears in any script or guide here. Scripts use `#includeXS`.
- **Contradicted advice.** Records 52 and 694 say unit names fail unless `random_map.def` is included by hand. The Italy header says it is automatic.
- **Dubious logs.** Record 1061 presents tool output as real; nothing here supports it.
- About 54 of 276 map-related answers are copies, or near copies, of scripts already in the repository.
- It uses the `contents`/`parts` format, not the `messages` format in the project brief.

Keep it as an archive. The questions may be reusable; the answers need checking one by one.

## 6. Other material

| Item | Use |
|---|---|
| `Guides/` (5 documents, 2000 to 2015) | Keep. Strong on classic syntax; predates Definitive Edition |
| `rms/aoc-rms-master/rms/grammar.py` | An existing RMS parser for classic scripts. A starting point |
| `Tools/xs-check-main` | XS script checker |
| `Tools/AoE2ScenarioParser-master` | Reads and writes scenario files |
| `Tools/genieutils-master`, `Advanced-Genie-Editor-master` | Game data files |
| `per/` | 51 files, all from the Jadwiga campaign; mostly `.per`/`.per2` pairs |
| `Tools/FFmpeg-master`, `vgmstream-master`, `wand-master` | General audio and image tools; not needed for RMS work |

## 7. Licensing

- The Maps Archive states GPL version 3. Tools carry their own licences.
- No licence file was found for `rms/misc`, `rms/Zetnus`, `aoc-rms-master` or `aoc-reference-data-master`.
- Many `rms/misc` files appear to be the game's own maps (Inferred).
- The original Ensemble guide (`RMSG.DOC`) permits non-commercial use only.
- `Erudition/` holds modern published texts in a public repository. *World History in Documents* says "All rights reserved". Consider removing them from public view.

## 8. Not done

No script was run in the game. No tool in `Tools/` was built or tested. XS and PER files were listed, not reviewed. The guides were searched, not checked for accuracy.
