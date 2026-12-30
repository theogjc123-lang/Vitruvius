# Hold the Forum

A two-player scenario for Age of Empires II: Definitive Edition. You are the Romans. Stand alone in the Forum to score a point a second; first to 300 wins. The Goths send a wave after 45 seconds, then faster and faster.

**Status: built and checked by program. Not yet played in the game.**

## Play
Copy `out/Hold the Forum.aoe2scenario` into your game's scenario folder. The script and the computer player's AI are inside it, so there is nothing else to install.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `forum.xs` | Counts the score and decides when a wave is due |
| `Forum Goths.per` | Stops the computer giving its soldiers other orders |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`forum.xs` and `build.py` share five variable numbers; change them in both. From the main folder, `python scripts/check_project.py projects/hold_the_forum` checks that everything still fits.
