# Teutoburg

A random map for Age of Empires II: Definitive Edition, for 2 to 8 players. Every home is a clearing with a single narrow road, and all the roads meet in a grove in the middle.

**Status: built and checked by program. Not yet played in the game.**

## Install
Copy the folder `out/Teutoburg` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Teutoburg.zip` to the official mods website. When you set up a game, look for **Teutoburg** among the custom maps.

## Play
| Where | What |
|---|---|
| Your clearing | 7 gold mines, 5 stone mines, berries, sheep, 2 boars |
| The grove, where all roads meet | 3 relics and the deer |
| Four hidden glades | 5 gold mines each, wolves, and 2 relics between them. No road leads there: cut your way in |

Your neighbour can only reach you by your own road, until he thinks of using an axe. Wood is everywhere, so watch your walls: they are made of trees.

## Files
| File | Job |
|---|---|
| `source/Teutoburg.rms` | The wood, the clearings, the roads and the objects |
| `build.py` | Draws the icon and packs the mod |
| `out/` | The finished mod and its zip |

Never change the files in `out`. Change those in `source`, then run `python build.py` (it needs `pip install pillow`).

## Watch for these when you first play it
1. Has every home exactly one road? The map guide says that the command we use joins homes to neutral lands only.
2. Are there four glades? On a small map with many players, some may find no room.
3. Does the gold lie in the glades, and not among the trees?
4. How soon do players cut through? If too soon, use a larger map.

Check with `python -m unittest tests/test_teutoburg.py`.
