# Gift of the Nile

A random map for Age of Empires II: Definitive Edition, for 2 to 8 players. One river, two green banks, and desert on both sides. Every five minutes the river floods and pays food for each farm on the black land beside it. How much depends on the height of the water, which is read out a minute before.

**Status: built and checked by program. The flood was tested outside the game. Not yet played in the game.**

![The river, the fords and four homes](map.png)

## Install
Copy the folder `out/Gift of the Nile` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Or upload `out/Gift of the Nile.zip` to the official mods website.

## Play
| Cubits | Pliny's word | Each riverside farm gives |
|---|---|---|
| 12 | Hunger | nothing |
| 13 | Still hungry | 8 food |
| 14 | Good cheer | 20 |
| 15 | Security | 30 |
| 16 | Delight | 45 |

- The first flood comes at 8:00, then one every 5 minutes. All five heights are equally likely.
- Farms within 12 tiles of the middle of the river count. Your town stands farther back, so the best fields are the hardest to guard.
- Three fords cross the water. Crocodiles live on the beaches.
- **Seats matter:** seats 1, 3, 5 and 7 have the west bank, the others the east. Give allies seats on the same side.
- Usual map sizes: Tiny for 2, Medium for 4, Normal for 6, Large for 8. On a larger map the river lies farther from home.

## Files
| File | Job |
|---|---|
| `source/Gift of the Nile.rms` | The land, the river and the starting objects |
| `source/nile.xs` | Reads the height, counts the farms, pays the food |
| `build.py` | Holds the widths and places; writes them into both; draws the icon; packs the mod |
| `out/` | The finished mod and its zip |

Change the files in `source` or `build.py`, never those in `out`, then run `python build.py` (it needs `pip install pillow`).

## Good to know
- The heights are Pliny the Elder's (Natural History 5.58). The amounts of food are ours, for play.
- Pastures and fish traps are not farms, so they are not paid.
- A farm still being built may already count.
- Computer players do not know about the flood.
- The map guide warns that XS files are not stored inside recorded games, so replays may need the mod installed.

## Watch for these when you first play it
1. Does the opening message appear? If not, the script was not loaded.
2. How wide is the green land? The map paints it with a brush of radius 12; if that brush is square, the green will reach about 17 tiles, and its outer strip will not be paid. Then raise `BLACK_LAND` in the script only.
3. Is each ford truly open for soldiers on foot?
4. Do all players see the same height at the same moment?
5. Is 45 food too much late in the game, with thirty farms?

Check with `python -m unittest tests/test_gift_of_the_nile.py`.
