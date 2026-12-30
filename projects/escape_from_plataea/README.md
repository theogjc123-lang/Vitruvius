# Escape from Plataea

A single-player scenario for Age of Empires II: Definitive Edition, after Thucydides 3.20-24. The town is walled in and starving. Count the bricks, build the ladders, take the two towers in a storm, and lead fourteen soldiers to the hills.

**Status: built and checked by program. Not yet played in the game.**

![The ground](map.png)

## Play
Copy `out/Escape from Plataea.aoe2scenario` into your game's scenario folder. The script and the computer player's AI are inside it.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the map, players, triggers and the finished scenario |
| `plataea.xs` | Counts bricks, food, noise and the enemy's answer |
| `Besiegers.per` | Keeps the guards at their posts, and shouts at the alarm |
| `out/` | The finished scenario |

## What history gave us
| Thucydides | In the scenario |
|---|---|
| Ladders measured by counting bricks | Stand a man by the wall for 30 uninterrupted counts |
| Two walls with towers between | A double ring, opened by the story |
| Six men to each of two towers | Twelve militia against eight sentinels |
| A falling tile gives the alarm | The alarm comes 40 seconds after the wall is climbed |
| The town attacks the opposite side | Four skirmishers delay the reserve by 45 seconds |
| False beacons confuse Thebes | A villager at the torches prevents the horsemen |
| They took the Thebes road | A wood and a guarded Athens road make it the better way |

Invented for play: the number of men, the wood and food, the patrol and the timings.

## Watch for these when you first play it
1. Do the guards fight back when attacked, although they start neutral?
2. Do old objectives leave the screen when a new one appears?
3. Can the twelve militia beat the sentinels before the alarm?
4. Does the patrol walk around the towers in the ring?

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`plataea.xs` and `build.py` share ten variable numbers, and the amounts of wood and men; change them in both. Check with `python scripts/check_project.py projects/escape_from_plataea` and `python -m unittest tests/test_plataea.py`.
