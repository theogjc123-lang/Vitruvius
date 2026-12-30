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
