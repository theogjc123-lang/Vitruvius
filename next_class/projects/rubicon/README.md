# Rubicon

A random map for Age of Empires II: Definitive Edition, for 2 to 8 players, with a script and a computer opponent of its own. A small river parts Gaul from Italy. Whoever leads five soldiers across it is named before everyone, and is paid for the daring. The opponent, Senatus, keeps the peace until an enemy crosses; then he makes war on that player.

**Status: built and checked by program. The crossing and the opponent's decisions were tested outside the game. Not yet played in the game.**

![The river, the fords and four homes](map.png)

## Install
Copy the folder `out/Rubicon` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Choose the map **Rubicon**, and **Senatus** as the computer player.

## Play
- Seats 1, 3, 5 and 7 have the north bank, the others the south. Give allies seats on the same side.
- Five soldiers on the other bank are a crossing. Scouts on horseback count as soldiers, villagers, monks and siege engines do not.
- The first crossing of each player brings 300 gold.
- If nobody crosses for 25 minutes, Senatus loses patience and marches against the nearest enemy.
- Usual map sizes: Tiny for 2, Medium for 4, Normal for 6, Large for 8.

## Files
| File | Job | Loaded by |
|---|---|---|
| `source/Rubicon.rms` | The land, the river and the starting objects | the game |
| `source/rubicon.xs` | Names and pays whoever crosses | the map, `#includeXS rubicon.xs` |
| `source/river.xs` | Knows where the river is | both scripts, `include "river.xs";` |
| `source/senate.xs` | Looks at the river for the opponent | the opponent, `(include "senate.xs")` |
| `source/Senatus.per` | Peace and war | the game, by the name of `Senatus.ai` |
| `source/Senatus/town.per` | Villagers, buildings, soldiers | `(load "Senatus/town")` |
| `build.py` | Holds the shared numbers, checks the links, packs the mod | you |

Change the files in `source` or `build.py`, never those in `out`, then run `python build.py` (it needs `pip install pillow`).

## Watch for these when you first play it
1. Does the message about the Rubicon appear at the start? If not, the map did not load its script.
2. Is there water, and is each ford open for soldiers on foot?
3. Cross with five soldiers. Does Senatus answer within about ten seconds? If not, he did not load `senate.xs`.
4. Does Senatus find the fords when he marches?
5. Does his town grow as fast as you would like?
