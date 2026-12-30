# Cincinnatus

A computer opponent for Age of Empires II: Definitive Edition. He farms. He builds. He asks to be left alone. Strike him, and he fights you, and only you, for sixteen minutes; then he lays down his power and goes back to his plough. Strike him again, and he comes again.

**Status: checked by program, and his rules were rehearsed against a pretend world. Not yet played in the game.**

## Install
Copy the folder `out/Cincinnatus` into your local mods folder:
`C:\Users\<you>\Games\Age of Empires 2 DE\<your number>\mods\local\`
Turn the mod on in the game, then choose **Cincinnatus** as the AI of a computer player.

## Files
| File | Job |
|---|---|
| `source/Cincinnatus.per` | The door: loads the others in the right order |
| `source/Cincinnatus/names.per` | Every shared number, with a name |
| `source/Cincinnatus/dictator.per` | War and peace |
| `source/Cincinnatus/economy.per` | Who works at what, new ages, better tools |
| `source/Cincinnatus/town.per` | Houses, farms, camps, workshops |
| `source/Cincinnatus/army.per` | The guard in peace, the levy in war |
| `build.py` | Checks that the files agree, then packs the mod |

Change the files in `source`, never those in `out`, then run `python build.py`.

## His temper
| He sees | He does |
|---|---|
| A wolf, or one scout | Nothing. His guard deals with it |
| Three or more enemy units in town, and a blow struck | War against the player who struck last |
| 14 soldiers and a quiet town | Marches, at most once in three minutes |
| Sixteen minutes gone, or that enemy defeated | Calls the army home |
| An ally's taunt 31 ("Attack an enemy now!") in peace | Declines politely |

The numbers are in `names.per`. Lower `raiders` for a touchier man; raise `term-length` for a longer grudge.

## Good to know
- He never starts a war. Alone against a player who ignores him, he only grows. Such a player can still win by a Wonder or relics, so agree on the victory you want.
- An enemy who shoots from outside his town (24 tiles) does not wake him.
- He plays by the rules: no extra resources, no hidden sight.
- He was written for land maps. He builds no ships.
- The sixteen minutes recall Livy, who says Cincinnatus gave up the dictatorship on the sixteenth day.

## Watch for these when you first play him
1. Does he say "I ask for four acres and a quiet road"? If not, his files were not found.
2. Does he reach the Castle Age while at peace?
3. Does he ignore your scout, and answer a real raid?
4. Does his army truly turn round at the end of the term?

From the main folder, `python -m unittest tests/test_cincinnatus.py` runs the rehearsal.
