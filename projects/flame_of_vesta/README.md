# The Flame of Vesta

A single-player scenario for Age of Empires II: Definitive Edition. One night, one fire, twelve minutes. Feed it with your wood, and keep the robbers from the temple until dawn.

**Status: built and checked by program. Whole nights were rehearsed outside the game. Not yet played in the game.**

![The hearth, the two sacred woods, the towers and the guards](map.png)

## Play
Copy `out/The Flame of Vesta.aoe2scenario` into your game's scenario folder. The script and the robbers' AI are inside it.

- The fire begins at 60 of 100 and loses 1 every 3 seconds. At 0 the night is lost.
- Any woman on the paved square feeds it: 2 each second, for 3 wood each second. She needs no order, and more women there do not feed it faster.
- **Watch the torches.** One stands for about 20 of fire. Five is a strong fire; one is nearly out.
- Robbers come every 90 seconds from 3:30, four at a time from the south-west. From 8:00 four more come from the north-east. Nobody announces them.

## Files
| File | Job |
|---|---|
| `build.py` | Makes the temple, the woods and the triggers |
| `flame.xs` | The fire, the torches, the robbers and the dawn |
| `Robbers.per` | Keeps the computer from giving the robbers orders of its own |
| `out/` | The finished scenario |

## Change and rebuild
`pip install AoE2ScenarioParser==0.9.9`, then `python build.py`. On Linux, the XS checker inside that package may first need permission to run (`chmod +x`).
`flame.xs` and `build.py` share four variable numbers; change them in both.
Check with `python scripts/check_project.py projects/flame_of_vesta` and `python -m unittest tests/test_flame_of_vesta.py`.

## Watch for these when you first play it
1. Does a woman straight from the woods count at the hearth?
2. Do four men-at-arms and two towers hold the first bands? If not, raise `FIRST_ROBBERS`.
3. Is wood scarce enough to matter? If you never worry, raise `WOOD` in `flame.xs`.
4. Can you see at a glance how many torches burn, even at night?
5. Do the torches change without a flicker?

The folder `first_version` holds the night as it was, with rain, a clock and numbers on the screen.
