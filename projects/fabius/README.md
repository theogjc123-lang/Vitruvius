# Fabius

A computer opponent for Age of Empires II: Definitive Edition, after Quintus Fabius Maximus, whom Rome called the Delayer. He refuses the great battle. He sends a few soldiers, stings, and is gone again. Only when he is clearly the stronger does he come with everything. On the lower difficulties he becomes a teacher.

**Status: checked by program, and his rules were rehearsed against a pretend world. Not yet played in the game.**

## Install
Copy the folder `out/Fabius` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Turn the mod on in the game, then choose **Fabius** as the AI of a computer player.

## His temper
| | Easiest, Standard | Moderate | Hard, Hardest, Extreme |
|---|---|---|---|
| First raid | 15:00, with a minute's warning in the chat | 12:00 | 9:00 |
| Between raids | 10 minutes | 7 minutes | 4 minutes |
| Soldiers, at most | 14 | 60 | 200 |
| Villagers, at most | 30 | 55 | 90 |
| The great battle | never | with 2 soldiers to your 1 | with 3 to your 2 |
| If you type **200** in the chat | goes home, and waits ten minutes | refuses | refuses |

He needs at least 8 soldiers to raid and at least 30 to give battle. A raid lasts 75 seconds.

## Files
| File | Job |
|---|---|
| `source/Fabius.per` | The door: loads the others in the right order |
| `source/Fabius/names.per` | Every shared number, with a name |
| `source/Fabius/level.per` | How hard he plays at each difficulty |
| `source/Fabius/delayer.per` | When to wait, sting and strike |
| `source/Fabius/economy.per` | Who works at what, new ages, better tools |
| `source/Fabius/town.per` | Houses, farms, camps, towers, workshops |
| `source/Fabius/army.per` | The soldiers and their arms |
| `build.py` | Checks that the files agree, then packs the mod |

Change the files in `source`, never those in `out`, then run `python build.py`. To make him kinder or crueller, change `level.per` only.

## Good to know
- He knows how many soldiers you have, even those he has not seen. The game gives this number to every AI that asks, and AI tournaments allow it.
- He takes no extra resources.
- He was written for land maps. He builds no ships.
- `attack-now` sends whoever is ready, so a raid may contain slow spearmen as well as horsemen.

## Watch for these when you first play him
1. Does he say "Take your time. I shall certainly take mine"? If not, his files were not found.
2. Do the raiders truly turn round after 75 seconds?
3. Does he reach the Castle Age?
4. On Standard, does the warning come a minute before the riders?
5. Type 200 in the chat, so that he can see it. Does he go home?

The folder `first_version` holds the Fabius who had no mercy.

From the main folder, `python -m unittest tests/test_fabius.py` runs the rehearsal.
