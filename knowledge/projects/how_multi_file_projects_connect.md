# How the files of a scenario project connect

Learned from `xs/aoe2tetris-main` (GPL v3; described here, not copied) and AoE2ScenarioParser 0.9.9.

## The parts in Tetris
| Part | Job |
|---|---|
| `src/aoe2tetris.py` and helpers | Python that places units, creates 6,588 triggers and writes the scenario |
| `src-scns/tetris-base.aoe2scenario` | A nearly empty scenario the build starts from |
| `xs-scripts/tetris.xs` | All the rules and memory of the game |
| `ai-files/Tetris Immobile AI.per` | Keeps computer players from moving their units |
| Data mod and visual mod | Explosions and silence. Not in the repository |

## The links
1. **Scenario to XS.** The scenario's Map section names the script (`Tetris`). Triggers call its functions through script-call effects and conditions.
2. **Calls are wrapped.** Each call is put in its own small function with a unique name (`_0`, `_1`, ...). The library's source warns that calling a function with values directly from a trigger fails silently.
3. **Shared numbers.** Variable IDs 0, 1 and 2 (Score, Level, Lines) are written in both `variables.py` and `tetris.xs`. Action numbers 1 to 8 are in both `action.py` and `tetris.xs`. A mismatch gives no error.
4. **Shared names.** On-screen text shows a variable by name, as in `<Score>`.
5. **Trigger order matters.** The game checks triggers from top to bottom each second. Tetris first declares every trigger in order, then fills them in.
6. **Scenario to AI.** Players two to eight use the AI by name.

## What newer tools change
Tetris players must copy `tetris.xs` by hand. AoE2ScenarioParser 0.9.9 can put both inside the scenario: `xs_manager.add_script(xs_file_path=...)` and `player.set_custom_ai(name, per_file_path=...)`. The library notes that a separate script file does not work for spectators.

## Example
`projects/hold_the_forum` applies this. `scripts/check_project.py` tests each link.

## A random map with a script, packed as a mod
Learned from the map guide, a published mod in `rms/` and the AI scripters' notes on XS. Example: `projects/seven_hills`.
- The folder mirrors the game: `resources/_common/random-map-scripts` for the map and its icon, `resources/_common/xs` for the script. `info.json` sits at the top.
- `#includeXS name.xs` loads the script. No quotation marks, so no spaces in the name. The file is sent to other players, but is not stored in recorded games.
- `xsTriggerVariable` and `xsSetTriggerVariable` work only in custom scenarios.
- `xsGetPlayerUnitIds` makes a new array each time unless given one to reuse. Two sources disagree on the order of its first two values. We follow the XS library list: player first, then object or class.
- In the zip for the mods website, `resources` must be at the top, not inside a folder with the mod's name.

**Better than matching numbers by hand:** keep shared values in one list and let the build program write them into every file.

## An AI in several files
Learned from the AI scripters' reference. Example: `projects/cincinnatus`.
- `(load "Folder/file")` pulls in another `.per`; no path beyond the AI folder, and no `.per` at the end. It stands between rules, never inside one.
- A `defconst` must be read before a rule uses its name, so load the names first.
- Let one file alone change the goal that holds the AI's state. The others only read it.
- The reference reports that `load-random` may not work in Definitive Edition, and that `include` for XS must come after every `load`.

## A question and an answer between a scenario and an AI
Example: `projects/camp_on_the_rhine`.
- Scenario to AI: the AI Script Goal effect, then `event-detected`. It stays true until `acknowledge-event`.
- AI to scenario: `up-set-signal`, then the AI Signal condition. It stays up until the AI lowers it.
- The two do not think at the same moment. A looping trigger can therefore see one signal several times. Let it fire once, and make it ready again when the signal is down.
- AI Signal works only in single player; for several players, use `fe-set-signal` and Multiplayer AI Signal.

## XS lists
`xsGetPlayerUnitIds` may leave old numbers at the end of a reused list. If you count things, wipe the list first, or some may be counted twice.

## Whole numbers and decimals in XS
The first number decides. `xsGetMapWidth() / 2.0` is a whole number, because the width is one. Put the width into a `float` first, then divide. Found by the XS checker in `projects/vesuvius` and `projects/circus_maximus`, where every rival would have run at speed 1 or 2.
`class` and `group` cannot be used as names in XS.

## One scenario, several rounds
Example: `projects/circus_maximus`. A trigger that must answer more than once loops, and sets its variable back to 0 in the same moment. Between rounds the script resets its own memory, and one trigger resets the ground.

## Difficulty in an AI
Example: `projects/fabius`. The game counts backwards: easiest 4, easy (Standard) 3, moderate 2, hard 1, hardest 0, extreme -1. So "easy or gentler" is `(difficulty >= easy)`. Let one file read the difficulty and set goals; the others read only the goals. The operator `c:/` rounds to the nearest whole number; `c:z/` cuts the rest off.

## Content in a list, for people who do not program
Example: `projects/sphinx_of_thebes`. Keep the words in a CSV file and let the build program make one trigger for each line. The script knows only numbers. Check the list and name the faulty line. Excel may write semicolons, an invisible mark at the start, or an encoding that is not UTF-8.

## Several maps from one source
Example: `projects/teutoburg`. The map script has marks; a list in the build program says what each mark becomes in each variant. Stop the build if a mark and the list do not agree.

## One road for every home
`create_connect_all_players_land` joins all homes to each other, and lands of the same zone are all joined in `create_connect_land_zones`. `create_connect_to_nonplayer_land` joins homes to neutral lands only; with one neutral land, each home gets one road. The guide reports a bug: it blocks every connection command after it.

## Looking for a villager
Villagers change their object number with their work (female: 293 plain, 218 woodcutter). Look for the type "civilian" and not for a number, unless they never work.

## Taking something away
Find every place where it lives: variable, settings, functions, triggers, texts. Remaining variables may keep their numbers; gaps do no harm.
