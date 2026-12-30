# Camp on the Rhine

A single-player scenario for Age of Empires II: Definitive Edition. You command a Roman camp on the wrong bank of the Rhine. By day the forest is silent. By night the tribes come. Hold the headquarters until the fifth sunrise, or end it early by burning theirs.

**Status: built and checked by program. The clock, the raids, the bribe and the watch were rehearsed outside the game. Not yet played in the game.**

![The ground: camp, tracks, watch hill and village](map.png)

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

**The bribe.** Send 200 gold to the Tribes with the ordinary tribute button, before dark. One chieftain keeps his half of the men at home that night; if the number is odd, the larger half stays. A second payment on the same day buys nothing more. Gold sent after dark counts for the next night.

**The watch hill.** Keep a man between the four flags, north-west of the camp. Twenty-five seconds before sunset he calls out where the tribes are gathering.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `camp.xs` | The clock, the watch, the bribe, the raids and the supply boat |
| `Tribes.per` | Sends the village out at sunset and calls it home at sunrise, and takes the bribe |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`camp.xs` and `build.py` share nine variable numbers, and `Tribes.per` and `build.py` share three event numbers and one signal; change them in both. Check with `python scripts/check_project.py projects/camp_on_the_rhine` and `python -m unittest tests/test_camp_on_the_rhine.py`.

## Watch for these when you first play it
1. Do the bands keep marching to the camp, or does the AI call them elsewhere?
2. Do the raiders truly turn round at sunrise?
3. Is the night dark, but not too dark to play?
4. Can six swordsmen, three archers and three towers hold the first night?
5. Does the tribute button reach an enemy? You need the market in the camp for it.

This is a single-player scenario. In a multiplayer game the AI Signal condition does not work; use `fe-set-signal` in the AI and the Multiplayer AI Signal condition instead.

The folder `first_version` holds the scenario as it was before the bribe and the watch hill were added.
