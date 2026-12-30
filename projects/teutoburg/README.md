# Teutoburg

Two random maps for Age of Empires II: Definitive Edition, for 2 to 8 players: the same great wood in summer and in winter. Every home is a clearing with a single narrow road, and all the roads meet in a grove in the middle.

**Status: built and checked by program. Not yet played in the game.**

![The two maps from above](map.png)

## Install
Copy the folder `out/Teutoburg` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Teutoburg.zip` to the official mods website. Both maps are in the one mod: look for **Teutoburg** and **Teutoburg Winter**.

## Play
| Where | What |
|---|---|
| Your clearing | 7 gold mines, 5 stone mines, berries, sheep, 2 boars |
| The grove, where all roads meet | 3 relics and the deer |
| Four hidden glades | 5 gold mines each, wolves, and 2 relics between them. No road leads there: cut your way in |

Your neighbour can only reach you by your own road, until he thinks of using an axe. Wood is everywhere, so watch your walls: they are made of trees.

| | Teutoburg | Teutoburg Winter |
|---|---|---|
| Berry bushes at home | 6 | 4 |
| Sheep at home | 8 | 10 |
| Deer in the grove | 6 | 3 |
| Wolves in each glade | 1 | 3 |

## Files
| File | Job |
|---|---|
| `source/Teutoburg.rms` | The wood, the clearings, the roads and the objects, for both seasons |
| `build.py` | Holds the list of seasons, makes one map for each, draws the icons and packs the mod |
| `out/` | The finished mod and its zip |

Never change the files in `out`. Change those in `source` or the list `SEASONS`, then run `python build.py` (it needs `pip install pillow`).

## One more season
Copy one block of `SEASONS` in `build.py`, give it a new name, and change its words. For autumn, for example, you need the name of a forest, a ground and a tree. If you forget a mark, the program tells you which.

## Watch for these when you first play it
1. Has every home exactly one road? The map guide says that the command we use joins homes to neutral lands only.
2. Are there four glades? On a small map with many players, some may find no room.
3. Does the gold lie in the glades, and not among the trees?
4. How soon do players cut through? If too soon, use a larger map.

Check with `python -m unittest tests/test_teutoburg.py`.

The folder `first_version` holds the single map, before winter came.
