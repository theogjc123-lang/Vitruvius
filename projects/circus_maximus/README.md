# Circus Maximus

A single-player scenario for Age of Empires II: Definitive Edition. Four chariots, three laps, one spina, and no fighting. You drive for the Blues, against the Reds, the Greens and the Whites. A season has three races, and you may wager on yourself.

**Status: built and checked by program. Whole seasons were rehearsed outside the game. Not yet played in the game.**

![The Circus: the sand, the spina, the stalls and the betting squares](map.png)

## Play
Copy `out/Circus Maximus.aoe2scenario` into your game's scenario folder. The script and the rivals' AI are inside it.

- The gate opens after 30 seconds. Drive north-east from the stalls, and keep the spina on your right all the way: clockwise. (The Romans went the other way. If you mind, there is work for you in `LINES` and `aim`.)
- There are four lines: the road, the far turn, the back straight and the near turn. A line that you miss is not counted.
- Hold Shift and click ahead to give several orders at once. The inner lane is the shortest.
- A lap counts when you cross the road. The race ends when somebody crosses it after three full laps.
- You always drive 2.0 tiles a second. A rival's speed is drawn again on every lap, from 1.80 to 2.15, and those in the outer lanes get a little more, because their road is longer.

**The wagers.** Before each start, send your clerk to one of the three squares south-east of the Circus.

| Square | Your stake |
|---|---|
| One torch | 50 gold |
| Two torches | 100 gold |
| Three torches | everything |

Win, and the stake comes back threefold. Second place returns it. Anything else, and it is gone. You begin with 100 gold, and you win the season if you hold 500 after three races. Small wagers alone cannot take you there.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the Circus, the triggers and the finished scenario |
| `circus.xs` | The countdown, the rivals' pace, the places, the wagers and the season |
| `Drivers.per` | Keeps the computer players from giving orders of their own |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`circus.xs` and `build.py` share seventeen variable numbers and the number of the chariot, 1962; change them in both. Check with `python scripts/check_project.py projects/circus_maximus` and `python -m unittest tests/test_circus_maximus.py`.

The chariot is the War Chariot of the Shu. If your game does not have it, use 448, the Scout Cavalry, in both files.

## Watch for these when you first play it
1. Do the rivals keep to their lanes, or do they jostle at the first turn?
2. Do they drive smoothly from line to line, or stop for a moment at each?
3. Can you win about every other race? If it is too easy, raise `SLOWEST_RIVAL` in `circus.xs`.
4. Does the war chariot truly run at the speed the script gives it?
5. Are the old chariots gone and the gate shut again before the second race?
6. Does the clerk's square count when he stands on its edge?

The folder `first_version` holds the single race, before the wagers and the season.
