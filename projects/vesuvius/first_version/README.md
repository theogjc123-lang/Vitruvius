# Vesuvius

A random map for Age of Empires II: Definitive Edition, for 2 to 8 players. One great mountain in the middle, with two relics and the best gold on its slopes.

**Status: built and checked by program. Not yet played in the game.**

## Install
Copy the folder `out/Vesuvius` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Vesuvius.zip` to the official mods website. When you set up a game, look for **Vesuvius** among the custom maps.

## Play
| Where | What |
|---|---|
| Your home | 7 gold mines, 4 stone mines, sheep, berries, boar and deer |
| The mountain | 24 gold mines in four groups, 10 stone mines, 2 relics |
| Elsewhere | Woods on the plain, 3 more relics |

The crater is 7 levels high. Soldiers above strike harder than soldiers below, so whoever holds the mountain is not easily moved.

## Files
| File | Job |
|---|---|
| `source/Vesuvius.rms` | The land, the mountain and the starting objects |
| `build.py` | Holds the size of the mountain, draws the icon, packs the mod |
| `out/` | The finished mod and its zip |

Change the files in `source` or `build.py`, never those in `out`, then run `python build.py` (it needs `pip install pillow`).

## Good to know
- The mountain has the same size on every map. On Tiny it fills the middle; on Giant it is a landmark.

## Watch for these when you first play it
1. Is the mountain square? Its base is, and the slopes may soften it.
2. Can villagers reach the gold on the slopes from below, and build a mining camp near it?
3. Is there room for towns on the smallest map?

Check with `python -m unittest tests/test_vesuvius.py`.
