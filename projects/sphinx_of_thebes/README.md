# The Sphinx of Thebes

A single-player scenario for Age of Empires II: Definitive Edition, without a single blow. The Sphinx asks, and you answer by standing on the right square. Solve five riddles before you have made three mistakes. You can write the riddles yourself.

**Status: built and checked by program. Whole games were rehearsed outside the game. Not yet played in the game.**

![The rock, the three squares, the thinker and his friends](map.png)

## Play
Copy `out/The Sphinx of Thebes.aoe2scenario` into your game's scenario folder. The script is inside it.

- A riddle appears at the top of the screen with three answers. You have 30 seconds.
- Send your thinker, the villager, to the square with one, two or three torches. Where he stands at the last second is your answer. Nowhere is a wrong answer.
- Each of the first two mistakes costs you a friend. The third costs you everything.
- The riddles come in a new order each time, and none comes twice in one game.

## Write your own riddles
Open `riddles.csv` in any spreadsheet or text editor. One line for each riddle, in this order:

| riddle | right | wrong | also wrong |
|---|---|---|---|
| I eat and I grow. Give me drink, and I die. What am I? | Fire | A wolf | A miser |

- Always write the right answer first. The program mixes the three, so nobody can guess by the square.
- You need at least 7 riddles. There is no upper limit in the program.
- In a plain text editor, put a riddle with a comma in it between "quotation marks". A spreadsheet does this by itself.
- Save as CSV UTF-8, then run `python build.py`. If a line is wrong, it tells you which one, and builds nothing.

## Files
| File | Job |
|---|---|
| `riddles.csv` | The riddles and their answers |
| `build.py` | Reads the riddles, makes the rock, the squares and the triggers |
| `sphinx.xs` | Chooses the riddles, keeps the time, judges |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`sphinx.xs` and `build.py` share nine variable numbers; change them in both. If you change `TO_SOLVE` or `LIVES` in `sphinx.xs`, you need at least TO_SOLVE + LIVES - 1 riddles.
Check with `python scripts/check_project.py projects/sphinx_of_thebes` and `python -m unittest tests/test_sphinx_of_thebes.py`.

## Watch for these when you first play it
1. Does the whole riddle fit at the top of the screen, with its three answers?
2. Does it stay there long enough? It is set to 28 seconds.
3. Can you see which square has one torch, and which has three?
4. Does the old riddle vanish before the next one comes?

The folder `first_version` holds the scenario with the riddles inside the program.
