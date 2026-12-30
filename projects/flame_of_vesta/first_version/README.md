# The Flame of Vesta

A single-player scenario for Age of Empires II: Definitive Edition. One night, one fire, twelve minutes. Feed it with your wood, and keep the robbers from the temple until dawn.

**Status: built and checked by program. Whole nights were rehearsed outside the game. Not yet played in the game.**

## Play
Copy `out/The Flame of Vesta.aoe2scenario` into your game's scenario folder. The script and the robbers' AI are inside it.

- The fire begins at 60 of 100 and loses 1 every 3 seconds. In the rain it loses 1 every second. At 0 the night is lost.
- Any woman on the paved square feeds it: 2 each second, for 3 wood each second. She needs no order, and more women there do not feed it faster.
- It rains for 40 seconds in every 3 minutes, for the first time at 2:30.
- Robbers come every 90 seconds from 3:30, four at a time from the south-west. From 8:00 four more come from the north-east.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the temple, the woods and the triggers |
| `flame.xs` | The fire, the rain, the robbers and the dawn |
| `Robbers.per` | Keeps the computer from giving the robbers orders of its own |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`flame.xs` and `build.py` share six variable numbers; change them in both.
Check with `python scripts/check_project.py projects/flame_of_vesta/first_version` and `python -m unittest tests/test_flame_of_vesta.py`.

## Watch for these when you first play it
1. Does a woman straight from the woods count at the hearth?
2. Do four men-at-arms and two towers hold the first bands? If not, raise `FIRST_ROBBERS`.
3. Is wood scarce enough to matter? If you never worry, raise `WOOD` in `flame.xs`.
