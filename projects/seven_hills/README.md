# The Seven Hills of Rome

A random map for Age of Empires II: Definitive Edition. Seven raised hills stand in the middle of the map, in their true order around the Palatine. Put soldiers on a hill, with no other player's soldiers there, and it is yours. It pays 20 gold a minute until someone takes it from you. Hold four and every hill pays half as much again.

**Status: built and checked by program. Not yet played in the game.**

![The hills](map.png)

## Install
Copy the folder `out/Seven Hills of Rome` into `Games\Age of Empires 2 DE\<your number>\mods\local` in your Windows user folder. Turn the mod on in the game and restart, so that the icon appears. `out/Seven Hills of Rome.zip` is the same mod, ready to upload to the official mods website.

## Files
| File | Job |
|---|---|
| `source/Seven Hills of Rome.rms` | The land, forests and starting objects |
| `source/seven_hills.xs` | Decides who holds each hill, and pays them |
| `build.py` | Holds the list of hills; writes it into both; draws the icon; packs the mod |
| `out/` | The finished mod and its zip |

Change the files in `source` or `build.py`, never those in `out`. To move the hills, change `RING` or `HILLS`, then run `python build.py` (it needs `pip install pillow`).

## Good to know
- The Tiber is missing, and the distances between the hills are regular. Only their order is Rome's.
- Allies count as rivals: a hill with two players' soldiers on it changes nothing.
- Villagers, monks and siege weapons cannot claim a hill.
- Computer players do not know about the hills. They may take one by accident.
- The map guide warns that XS files are not stored inside recorded games, so replays may need the mod installed.

## Watch for these when you first play it
1. Does the opening message appear? If not, the script was not loaded.
2. Does a hill change hands within a few seconds?
3. Is the message sent to every player?
4. Does the game stay smooth late on, with large armies?
5. Is each flag on top of its hill?

Check with `python -m unittest tests/test_seven_hills.py`.
