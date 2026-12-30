# The Sphinx of Thebes

A single-player scenario for Age of Empires II: Definitive Edition, without a single blow. The Sphinx asks, and you answer by standing on the right square. Solve five riddles before you have made three mistakes.

**Status: built and checked by program. Whole games were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/The Sphinx of Thebes.aoe2scenario` into your game's scenario folder. The script is inside it.

- A riddle appears at the top of the screen with three answers. You have 30 seconds.
- Send your thinker, the villager, to the square with one, two or three torches. Where he stands at the last second is your answer. Nowhere is a wrong answer.
- Each of the first two mistakes costs you a friend. The third costs you everything.
- The riddles come in a new order each time, and none comes twice in one game.

## Files
| File | Job |
|---|---|
| `build.py` | Holds the riddles, makes the rock, the squares and the triggers |
| `sphinx.xs` | Chooses the riddles, keeps the time, judges |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`sphinx.xs` and `build.py` share nine variable numbers; change them in both. If you change `TO_SOLVE` or `LIVES` in `sphinx.xs`, you need at least TO_SOLVE + LIVES - 1 riddles.
Check with `python scripts/check_project.py projects/sphinx_of_thebes/first_version` and `python -m unittest tests/test_sphinx_of_thebes.py`.

## Watch for these when you first play it
1. Does the whole riddle fit at the top of the screen, with its three answers?
2. Does it stay there long enough? It is set to 28 seconds.
3. Can you see which square has one torch, and which has three?
4. Does the old riddle vanish before the next one comes?
