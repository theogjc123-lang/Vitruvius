# Fabius

A computer opponent for Age of Empires II: Definitive Edition, after Quintus Fabius Maximus, whom Rome called the Delayer. He refuses the great battle. He sends a few soldiers, stings, and is gone again. Only when he is clearly the stronger does he come with everything.

**Status: checked by program, and his rules were rehearsed against a pretend world. Not yet played in the game.**

## Install
Copy the folder `out/Fabius` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Turn the mod on in the game, then choose **Fabius** as the AI of a computer player.

## His temper
| He sees | He does |
|---|---|
| Nine minutes gone, and 8 soldiers at home | Sends about a third of them to sting you for 75 seconds |
| Four minutes since the last raid ended | Does it again |
| His own town struck during a raid | Calls the raiders home |
| The Castle Age, 30 soldiers, and three to your two | Comes with nearly everyone |
| Fewer soldiers than you, in that battle | Goes home, and waits for another day |

## Files
| File | Job |
|---|---|
| `source/Fabius.per` | The door: loads the others in the right order |
| `source/Fabius/names.per` | Every shared number, with a name |
| `source/Fabius/delayer.per` | When to wait, sting and strike |
| `source/Fabius/economy.per` | Who works at what, new ages, better tools |
| `source/Fabius/town.per` | Houses, farms, camps, towers, workshops |
| `source/Fabius/army.per` | The soldiers and their arms |
| `build.py` | Checks that the files agree, then packs the mod |

Change the files in `source`, never those in `out`, then run `python build.py`. His temper is in `names.per`.

## Good to know
- He knows how many soldiers you have, even those he has not seen. The game gives this number to every AI that asks, and AI tournaments allow it.
- He takes no extra resources.
- He was written for land maps. He builds no ships.
- `attack-now` sends whoever is ready, so a raid may contain slow spearmen as well as horsemen.

## Watch for these when you first play him
1. Does he say "Take your time. I shall certainly take mine"? If not, his files were not found.
2. Do the raiders truly turn round after 75 seconds?
3. Does he reach the Castle Age?

From the main folder, `python -m unittest tests/test_fabius.py` runs the rehearsal.
