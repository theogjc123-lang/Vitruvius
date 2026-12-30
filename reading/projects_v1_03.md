# Projects of several files, page 3 of 3

### 12

> **They ask:** hello! i'd love a small moody scenario about the vestal virgins. you have to keep the sacred flame burning through the night, it eats wood, and there's rain and thieves and stuff making it harder. one player, 10 to 15 minutes. definitive edition

**Vitruvius:** Salve! Six women, one fire, and the good fortune of Rome hanging on a stack of firewood. When the flame died in the real temple, the whole city held its breath. Yours has twelve minutes to go until dawn.

## The plan
You install one file. The finished scenario carries the script and the AI inside it.

1. `flame.xs`: the fire, the rain, the robbers and the dawn.
2. `Robbers.per`: a very short AI, so that the robbers obey the scenario and nobody else.
3. `build.py`: makes the temple, the two woods and the triggers, and joins the others to them.
4. `README.md`: how to play, change and rebuild it.

**The one hard choice** in this night is where your women are. In the woods they bring wood. At the hearth they burn it. Six pairs of hands are never quite enough, and every ninety seconds somebody comes over the grass with a knife.

**How they connect**
- Six scenario variables. A trigger looks in every second whether somebody stands at the hearth, and sets `KEEPER`. The script reads it, takes the wood and feeds the flame.
- For rain, robbers and the end, the script raises a variable, and a trigger answers and lowers it again.

**A trap, avoided.** A villager who has cut wood is, for the game, another object than one who has not: the plain woman is number 293, the woodcutter 218. A trigger that looks for 293 at the hearth would miss exactly the women who carry the wood. So ours looks for any civilian.

## `flame.xs`
````xs
// The flame of Vesta: the fire, the rain, the robbers and the dawn.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_FLAME = 0;          // 0 to 100
const int VAR_KEEPER = 1;         // 1 when a woman of yours stands at the hearth
const int VAR_SECONDS = 2;        // until dawn
const int VAR_RAIN = 3;           // 1 it begins, 2 it ends; set back to 0 by the trigger that answers it
const int VAR_ROBBERS = 4;        // how many bands to send now, 1 or 2; set back to 0 likewise
const int VAR_ENDING = 5;         // 1 dawn, 2 the fire is out

const int FULL = 100;
const int NIGHT = 720;            // seconds
const int BURNS_EVERY = 3;        // the fire loses 1 in this many seconds; in the rain, 1 every second
const int FEED = 2;               // what a keeper adds each second
const float WOOD = 3.0;           // what that costs
const int FIRST_RAIN = 150;
const int RAIN_EVERY = 180;
const int RAIN_LASTS = 40;
const int FIRST_ROBBERS = 210;
const int ROBBERS_EVERY = 90;
const int DOUBLE_FROM = 480;      // after this, two bands at a time

int now = 0;
int flame = 60;
bool over = false;

bool raining() {
    if (now < FIRST_RAIN) {
        return (false);
    }
    return ((now - FIRST_RAIN) % RAIN_EVERY < RAIN_LASTS);
}

void weather() {
    if (now >= FIRST_RAIN) {
        int since = (now - FIRST_RAIN) % RAIN_EVERY;
        if (since == 0) {
            xsSetTriggerVariable(VAR_RAIN, 1);
        }
        if (since == RAIN_LASTS) {
            xsSetTriggerVariable(VAR_RAIN, 2);
        }
    }
}

void burn() {
    if (raining() || now % BURNS_EVERY == 0) {
        flame = flame - 1;
    }
    float wood = xsPlayerAttribute(1, cAttributeWood);
    if (xsTriggerVariable(VAR_KEEPER) == 1 && wood >= WOOD && flame < FULL) {
        flame = flame + FEED;
        xsSetPlayerAttribute(1, cAttributeWood, wood - WOOD);
    }
    if (flame > FULL) {
        flame = FULL;
    }
}

void robbers() {
    if (now >= FIRST_ROBBERS && now < NIGHT - 30 && (now - FIRST_ROBBERS) % ROBBERS_EVERY == 0) {
        if (now >= DOUBLE_FROM) {
            xsSetTriggerVariable(VAR_ROBBERS, 2);
        } else {
            xsSetTriggerVariable(VAR_ROBBERS, 1);
        }
    }
}

// Called once every game second by the "Tick" trigger.
void flameTick() {
    if (over == false) {
        now = now + 1;
        weather();
        burn();
        robbers();
        if (flame <= 0) {
            flame = 0;
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 2);
        } else if (now >= NIGHT) {
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 1);
        }
    }
    xsSetTriggerVariable(VAR_FLAME, flame);
    xsSetTriggerVariable(VAR_SECONDS, NIGHT - now);
}
````

## `Robbers.per`
````per
; Robbers: the computer gives no orders of its own, so the bands obey the scenario,
; which sends them to the temple. build.py puts this text inside the scenario.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-gather-defense-units 0)
	(disable-self)
)
````

## `build.py`
> *[File of 8,331 characters, whole in the lesson itself.]*

## `README.md`
````markdown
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
````

## Before nightfall
Run `python build.py`; it stops if the XS checker finds a fault. Then try to neglect the fire on purpose: it should die after not quite three minutes.

I have rehearsed whole nights outside the game: a careful keeper reaches the dawn, a careless one does not, and with no wood there is no hope. Whether your four guards can hold the robbers, only a real night can tell. If they cannot, raise `FIRST_ROBBERS` in `flame.xs`.

> **They ask:** ok so i love the idea, but there is too much going on. the rain just feels unfair, and i don't want numbers and a timer in my face, it kills the mood. can the fire itself show how it's doing? and fewer messages please. less, basically

**Vitruvius:** You are right, and it is the harder half of the craft. I gave you a night full of announcements. Now you shall have a night.

## What is gone
- **The rain**, wholly: from the script, from the triggers, and from the text.
- **The clock and the number of the flame.** One line stays on the screen: "Keep the flame alive until dawn."
- **The messages about robbers.** You will see them, or you will not.

## What is new
**The fire shows itself.** The hearth has between one torch and five. Five is a strong fire. When there is only one, run.

`flame.xs` counts as before, but tells the triggers only when the number of torches should change. `build.py` has five small triggers, one for each size of fire, which clear the hearth and light it anew.

**Two cares in taking things away**
- To delete something, one must find every place where it lives. Rain had a variable, three settings, two functions and two triggers. If only the triggers had gone, the fire would still have burned faster now and then, and nobody would have known why.
- The variables that remain keep their old numbers, so there are gaps: 1, 4, 5 and 6. That looks untidy and is quite safe. To renumber them for beauty would mean changing both files at once, for nothing.

**One trap, avoided.** At the border between two sizes, the fire would flicker: fed, burned, fed, burned. So a torch is lit at once, but goes out only when the fire has sunk clearly below its mark.

`Robbers.per` is unchanged.

## `flame.xs`
````xs
// The flame of Vesta: the fire, the robbers and the dawn.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_KEEPER = 1;         // 1 when a woman of yours stands at the hearth
const int VAR_ROBBERS = 4;        // how many bands to send now, 1 or 2; set back to 0 by the trigger that answers it
const int VAR_ENDING = 5;         // 1 dawn, 2 the fire is out
const int VAR_FIRE = 6;           // how many torches to show, 1 to 5; set only when that changes

const int FULL = 100;
const int NIGHT = 720;            // seconds
const int BURNS_EVERY = 3;        // the fire loses 1 in this many seconds
const int FEED = 2;               // what a keeper adds each second
const float WOOD = 3.0;           // what that costs
const int TORCH = 20;             // each torch stands for this much fire
const int SLACK = 5;              // a torch goes out only this far below its mark, or it would flicker
const int FIRST_ROBBERS = 210;
const int ROBBERS_EVERY = 90;
const int DOUBLE_FROM = 480;      // after this, two bands at a time

int now = 0;
int flame = 60;                   // 0 to 100
int torches = 3;                  // what the player sees now
bool over = false;

void burn() {
    if (now % BURNS_EVERY == 0) {
        flame = flame - 1;
    }
    float wood = xsPlayerAttribute(1, cAttributeWood);
    if (xsTriggerVariable(VAR_KEEPER) == 1 && wood >= WOOD && flame < FULL) {
        flame = flame + FEED;
        xsSetPlayerAttribute(1, cAttributeWood, wood - WOOD);
    }
    if (flame > FULL) {
        flame = FULL;
    }
}

// One torch for every 20 of fire that has begun: 1 to 20 is one, 81 to 100 is five.
void show() {
    int wanted = (flame + TORCH - 1) / TORCH;
    if (wanted > torches || flame <= (torches - 1) * TORCH - SLACK) {
        if (wanted > 0) {
            torches = wanted;
            xsSetTriggerVariable(VAR_FIRE, torches);
        }
    }
}

void robbers() {
    if (now >= FIRST_ROBBERS && now < NIGHT - 30 && (now - FIRST_ROBBERS) % ROBBERS_EVERY == 0) {
        if (now >= DOUBLE_FROM) {
            xsSetTriggerVariable(VAR_ROBBERS, 2);
        } else {
            xsSetTriggerVariable(VAR_ROBBERS, 1);
        }
    }
}

// Called once every game second by the "Tick" trigger.
void flameTick() {
    if (over == false) {
        now = now + 1;
        burn();
        robbers();
        show();
        if (flame <= 0) {
            flame = 0;
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 2);
        } else if (now >= NIGHT) {
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 1);
        }
    }
}
````

## `Robbers.per`
````per
; Robbers: the computer gives no orders of its own, so the bands obey the scenario,
; which sends them to the temple. build.py puts this text inside the scenario.

(defrule
	(true)
=>
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-gather-defense-units 0)
	(disable-self)
)
````

## `build.py`
> *[File of 8,409 characters, whole in the lesson itself.]*

## `README.md`
````markdown
# The Flame of Vesta

A single-player scenario for Age of Empires II: Definitive Edition. One night, one fire, twelve minutes. Feed it with your wood, and keep the robbers from the temple until dawn.

**Status: built and checked by program. Whole nights were rehearsed outside the game. Not yet played in the game.**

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
````

## Before the quiet night
Replace all the files and run `python build.py` again. Then let the fire sink once, and watch the torches go: from three to two after about 75 seconds, and to one a minute later. At three minutes it is dark.

The night is a little easier without the rain. If it has become too easy, raise `WOOD` in `flame.xs` from 3 to 4. That adds no noise, only worry.

*Simplex munditiis*, says Horace of something else entirely: plain, in its elegance.

---

[Back to the list](README.md)
