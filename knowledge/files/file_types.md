# File types of Age of Empires II

"Checked" means we opened a real file of that kind, or the reference named beside it describes it.

## What you write
| File | Kind | Job | Checked |
|---|---|---|---|
| `.rms` | text | random map script | many files |
| `.rms2`, `.inc`, `.def` | text | pieces a map can include with `#include_drs` | map guide |
| `.xs` | text | XS script: calculations and changes during play | many files |
| `.per` | text | rules for a computer player | many files |
| `.ai` | empty | partner of the `.per` with the same name | one file |
| `.per2` | text | twin of a `.per`, found beside official campaign AIs. Purpose not documented | 26 files; 25 are exact copies of their `.per` |
| `.json` | text | settings, such as a map's icon; `civTechTrees.json` holds the technology trees | map guide; the tech tree project |
| `.txt` | text | the game's words: `key-value-strings-utf8.txt`, one for each language | openage |
| `.palx`, `.pal` | text | tables of colours for pictures and players | openage |
| triggers | inside a scenario | conditions and effects, made in the editor or by Python | built here |

## What the game or editor saves
| File | Kind | Holds | Checked |
|---|---|---|---|
| `.aoe2scenario` | binary | Definitive Edition scenario | built and read here |
| `.scx` | binary | older scenario | the AgeScx library |
| `.aoe2record` | binary | recorded game, HD 4.6 and later, and DE | read here |
| `.xsdat` | binary | numbers and text saved by an XS script with `xsCreateFile` | XS reference |
| `.mgl`, `.mgx`, `.mgz` | binary | older recorded games: Age of Kings, The Conquerors, UserPatch | the mgz library |

## Game data, pictures and sound
| File | Holds | Tool |
|---|---|---|
| `.dat` | units, technologies, civilizations | Advanced Genie Editor; `genieutils-py` |
| `.drs` | archive of the older games | openage |
| `.slp` | pictures, older games and HD | openage |
| `.smp`, `.smx` | pictures, early Definitive Edition | openage |
| `.sld` | pictures, Definitive Edition since build 66692 | sld-extractor; openage |
| `.dds` | textures and icons | ddstronk, ImageMagick |
| `.png`, `.jpg` | a map's icon; a mod's thumbnail | any picture program |
| `.wav` | sound, older games | any sound program |
| `.bina` | colour tables and other data inside a `.drs`, older games | openage |
| `.dll` | the game's words, older games (`language.dll`) | openage |
| `.wem`, `.bnk` | sound | vgmstream, wwiser |

## Conversions
| From | To | State |
|---|---|---|
| scenario | readable text, XS, AI | works: `projects/converters` |
| replay | spreadsheet | works: `projects/converters` |
| replay | JSON | works: `mgz.model.parse_match` and `serialize` |
| replay | scenario | works, opening map only: `projects/converters` |
| picture | scenario ground | works: `projects/converters` |
| spreadsheet | XS | works: `projects/converters` |
| XS and `.per` | inside a scenario | works: `build.py` in each project |
| random map | scenario | in the scenario editor; not run here |
| sound | 48 kHz WAV | works: FFmpeg |
| `.dat` | JSON | tools exist; no `.dat` file here to test |
| `.sld` | picture | tools exist; no `.sld` file here to test |
| `.wem` | WAV | tools exist; no `.wem` file here to test |
| scenario | random map script | no faithful conversion |
| JSON | replay | no tool known |

## Still missing here
Campaign files (`.aoe2campaign`): we have no example or reference yet. We have references, but no real samples, for language files, `.xsdat`, `.palx`, `.sld`, `.dat` and `.wem`.

## Faults found in the old lessons
- "PER format is version-dependent binary." It is plain text.
- Saving with AoE2ScenarioParser updates a scenario's version. It does not: 1.41 stayed 1.41.
- An FFmpeg command with `-soxr_precision` after `-resampler soxr`. FFmpeg refused it.
- The SLD header with "Opacity" straight after the frame count. Two other fields come first.
