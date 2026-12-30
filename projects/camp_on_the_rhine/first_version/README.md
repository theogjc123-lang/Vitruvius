# Camp on the Rhine

A single-player scenario for Age of Empires II: Definitive Edition. You command a Roman camp on the wrong bank of the Rhine. By day the forest is silent. By night the tribes come. Hold the headquarters until the fifth sunrise, or end it early by burning theirs.

**Status: built and checked by program. The clock, the raids and the orders to the AI were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/Camp on the Rhine.aoe2scenario` into your game's scenario folder. The script and the computer player's AI are inside it, so there is nothing else to install.

| Night | Bands of four | They come from |
|---|---|---|
| 1 | 2 | one side |
| 2 | 3 | one side |
| 3 | 4 | one side |
| 4 | 5 | changing sides |
| 5 | 6 | changing sides |

The first sunset comes after 3 minutes. After that, a day and a night last two and a half minutes each. A supply boat lands 200 food, 100 wood and 100 gold at every sunrise.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `camp.xs` | The clock, the raids and the supply boat |
| `Tribes.per` | Sends the village out at sunset and calls it home at sunrise |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`camp.xs` and `build.py` share six variable numbers, and `Tribes.per` and `build.py` share two event numbers; change them in both. Check with `python scripts/check_project.py projects/camp_on_the_rhine/first_version` and `python -m unittest tests/test_camp_on_the_rhine.py`.

## Watch for these when you first play it
1. Do the bands keep marching to the camp, or does the AI call them elsewhere?
2. Do the raiders truly turn round at sunrise?
3. Is the night dark, but not too dark to play?
4. Can six swordsmen, three archers and three towers hold the first night?
