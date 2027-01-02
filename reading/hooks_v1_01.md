# How the files of a mod take hold of each other: map, XS and computer opponent, page 1 of 1

### 1

> **They ask:** Vitruvius, build me the Rubicon! A random map with the river in the middle, something that notices when a player marches an army over it, and a computer opponent who leaves everyone in peace until that happens and then goes to war. All the files please. Definitive Edition.

**Vitruvius:** Salve, Imperator! One small river, and the whole Republic hangs upon it. Caesar brought a single legion to its bank; five soldiers shall suffice for you.

## The plan
One mod with three parts that must take hold of each other:

1. **The map** paints the river and its three fords, and loads `rubicon.xs`.
2. **The script** looks at one player each second. Whoever has five soldiers on the far bank is named before all, and paid 300 gold once.
3. **The opponent, Senatus,** builds his town in peace. When an enemy crosses, he makes war on that player and no other.

**The one trap.** It would be natural to let the map's script tell Senatus that someone has crossed. It cannot: every computer opponent runs its XS apart from the map, with variables of its own, and the message would vanish without an error. So Senatus gets a small script, `senate.xs`, and looks at the river himself. What both must know, namely where the river lies and who counts as across, stands once in `river.xs`, and both include it.

**How the files connect**

| From | To | By |
|---|---|---|
| `Rubicon.rms` | `rubicon.xs` | `#includeXS rubicon.xs`, without quotation marks |
| `rubicon.xs`, `senate.xs` | `river.xs` | `include "river.xs";` |
| `Senatus.per` | `Senatus/town.per` | `(load "Senatus/town")` |
| `Senatus.per` | `senate.xs` | `(include "senate.xs")`, after every `load` |
| `Senatus.per` | the function | `(xs-script-call "askTheRiver")` |
| `senate.xs` | the rules | `xsSetGoal`, into goal 101 |

Numbers that two files share, such as the goal and the width of the bank, are written once in `build.py`, which puts them where a mark like `@BANK@` stands.

## `source/Rubicon.rms`
> *[Map of 3,916 characters, whole in the lesson itself.]*

## `source/river.xs`
> *[File of 3,353 characters, whole in the lesson itself.]*

## `source/rubicon.xs`
````xs
// The Rubicon, for the map: tells everyone who has crossed, and pays the legion once.
// The map script loads this file with #includeXS.

include "river.xs";

const int LEGION_PAY = 300;      // gold for a player's first crossing

int crossedBefore = -1;
int nextPlayer = 1;              // one player is examined each second, to keep the game smooth

rule rubiconWatch
    active
    minInterval 1
    maxInterval 1
{
    if (riverReady == false) {
        setUpRiver();
        crossedBefore = xsArrayCreateInt(9, 0, "rubiconCrossed");
        xsChatData("This is the Rubicon. Whoever leads %d soldiers across it, begins a war.", LEGION);
    }
    if (xsGetPlayerInGame(nextPlayer)) {
        if (xsArrayGetInt(crossedBefore, nextPlayer) == 0) {
            if (hasCrossed(nextPlayer)) {
                xsArraySetInt(crossedBefore, nextPlayer, 1);
                xsSetPlayerAttribute(nextPlayer, cAttributeGold, xsPlayerAttribute(nextPlayer, cAttributeGold) + LEGION_PAY);
                xsChatData("Alea iacta est! Player %d has crossed the Rubicon.", nextPlayer);
            }
        }
    }
    nextPlayer = nextPlayer + 1;
    if (nextPlayer > 8) {
        nextPlayer = 1;
    }
}
````

## `source/senate.xs`
````xs
// The ears of the Senate: the computer opponent loads this file with (include "senate.xs").
// Every AI runs its scripts apart from the map, so it cannot read the variables of rubicon.xs. It looks for itself.
// This file only looks and never changes the game: an AI's script runs on the host's computer alone.

include "river.xs";

const int GOAL_CROSSER = @GOAL_CROSSER@;    // gl-crosser in Senatus.per

int asked = 0;

// The AI calls this by name, so it has no parameters. It looks at one player each time, and writes
// the number of that player into the goal if an army of theirs is across, or else 0.
bool askTheRiver() {
    if (riverReady == false) {
        setUpRiver();
    }
    asked = asked + 1;
    if (asked > 8) {
        asked = 1;
    }
    int answer = 0;
    if (xsGetPlayerInGame(asked)) {
        if (hasCrossed(asked)) {
            answer = asked;
        }
    }
    xsSetGoal(GOAL_CROSSER, answer);
    return (true);
}
````

## `source/Senatus.per`
````per
; Senatus: a computer opponent who keeps the peace until someone crosses the Rubicon.
; For the map Rubicon. The game lists this file by its name.

(load "Senatus/town")
(include "senate.xs")            ; after every load, or the script is not loaded

(defconst gl-crosser @GOAL_CROSSER@)        ; senate.xs writes the number of a player here, or 0
(defconst gl-war 102)            ; 0 peace, 1 war
(defconst t-river 1)
(defconst t-patience 2)
(defconst t-march 3)
(defconst host 12)               ; soldiers he wants before he marches
(defconst patience 1500)         ; seconds of peace, if nobody crosses
(defconst next-march 180)

(defrule
	(true)
=>
	(set-goal gl-crosser 0)
	(set-goal gl-war 0)
	(enable-timer t-river 3)
	(enable-timer t-patience patience)
	(set-strategic-number sn-number-attack-groups 0)
	(chat-to-all "The law is old and the river is small. Do not cross it.")
	(disable-self)
)

; Peace: every second he asks the river about one player.
(defrule
	(goal gl-war 0)
	(timer-triggered t-river)
=>
	(xs-script-call "askTheRiver")
	(enable-timer t-river 1)
)
; Nobody came. Then he goes himself, against the nearest enemy.
(defrule
	(goal gl-war 0)
	(timer-triggered t-patience)
=>
	(up-find-player enemy find-closest gl-crosser)
	(chat-to-all "We have waited long enough.")
	(enable-timer t-patience 300)
)
(defrule
	(goal gl-war 0)
	(up-compare-goal gl-crosser >= 1)
=>
	(up-modify-sn sn-target-player-number g:= gl-crosser)
)
; An ally, or he himself, may cross. Only an enemy brings war.
(defrule
	(goal gl-war 0)
	(up-compare-goal gl-crosser >= 1)
	(player-in-game target-player)
	(stance-toward target-player enemy)
=>
	(set-goal gl-war 1)
	(enable-timer t-march 5)
	(chat-to-all "Let the consuls see to it that the Republic takes no harm!")
)
(defrule
	(goal gl-war 0)
=>
	(set-strategic-number sn-target-player-number 0)
)

; War: again and again against the one who crossed, until they are gone.
(defrule
	(goal gl-war 1)
	(timer-triggered t-march)
	(military-population >= host)
	(player-in-game target-player)
	(not (town-under-attack))
=>
	(set-strategic-number sn-percent-attack-soldiers 90)
	(attack-now)
	(enable-timer t-march next-march)
)
(defrule
	(goal gl-war 1)
	(not (player-in-game target-player))
=>
	(up-reset-attack-now)
	(set-goal gl-war 0)
	(set-goal gl-crosser 0)
	(enable-timer t-patience patience)
	(chat-to-all "The Republic has peace again.")
)
````

## `source/Senatus/town.per`
> *[File of 8,203 characters, whole in the lesson itself.]*

## `build.py`
> *[File of 7,192 characters, whole in the lesson itself.]*

## Before you cross
Put the files into a folder as they are named here, run `python build.py`, and copy `out/Rubicon` into your local mods folder. Choose the map Rubicon and the computer player Senatus. Odd seats have the north bank, even seats the south.

I have tried the crossing and the decisions of Senatus outside the game, but I have not seen them played. Look first for the message about the Rubicon: if it is missing, the map did not load its script. Then cross with five soldiers and wait ten seconds. If Senatus stays silent, look at his `include`.

*Iacta alea est*, as Suetonius has Caesar say. Or do you still hesitate?

---

### 2

> **They ask:** How do I hook an XS script to my random map?

**Vitruvius:** With one line in the map, `#includeXS` and the name of the file:

```rms
<PLAYER_SETUP>
random_placement
#includeXS greeting.xs
```

And `greeting.xs`:

```xs
void main() {
    xsChatData("The map has found its script.");
}
```

`main()` runs by itself when the map is made. In a mod the map lies in `resources/_common/random-map-scripts` and the script in `resources/_common/xs`. Write no quotation marks around the name, and give the file a name without spaces.

---

### 3

> **They ask:** whats the smallest test to see if my rms really loads the xs file

**Vitruvius:** Let the script say one sentence:

```rms
<PLAYER_SETUP>
random_placement
#includeXS greeting.xs
```

And `greeting.xs`:

```xs
void main() {
    xsChatData("The map has found its script.");
}
```

If the sentence appears in the chat when the game begins, the hook holds. If not, look at the name, at the ending `.xs`, and whether the file lies in the `xs` folder.

---

### 4

> **They ask:** `#includeXS "my script.xs"` does nothing in my map. Why?

**Vitruvius:** The quotation marks are at fault: `#includeXS` does not accept them around the name. Without them a name with a space cannot be written, so rename the file as well:

```rms
#includeXS my_script.xs
```

---

### 5

> **They ask:** How can my XS do something again and again on a random map, not only at the start?

**Vitruvius:** With a rule. `main()` runs once; an active rule runs again and again:

```xs
rule everyMinute
    active
    minInterval 60
    maxInterval 60
{
    xsChatData("%d seconds have passed.", xsGetGameTime());
}
```

The map needs nothing more than its `#includeXS` line.

---

### 6

> **They ask:** Can the XS of my random map set a goal for the computer player?

**Vitruvius:** No, not by `xsSetGoal` from the map's script. That function writes into the goals of the AI that runs the script, and every AI runs its XS apart from the map.

Let the AI load a script of its own and look for itself:

```per
(include "watch.xs")

(defrule
	(true)
=>
	(xs-script-call "lookAround")
)
```

In `watch.xs` the function `lookAround` may then call `xsSetGoal(101, 1);`, and the rules ask `(goal 101 1)`.

---

### 7

> **They ask:** My map's xs and my AI's xs both include the same file, but a variable changed in one is not changed in the other. Is that a bug?

**Vitruvius:** No, that is how it works. Each of them runs its own copy, with its own variables. What they share is the text of the file: the sums and the constants, not the memory.

So let both work out the same thing from what they see in the game, such as where the soldiers stand. Then they agree without speaking to each other.

---

### 8

> **They ask:** In which order do load and include go in a .per file?

**Vitruvius:** Every `load` first, then the `include`:

```per
(load "Senatus/town")
(include "senate.xs")
```

`load` brings in another `.per` file, `include` an `.xs` file. If a `load` comes after the `include`, the script may not be loaded, and no error tells you.

---

### 9

> **They ask:** where do i put the xs file for my AI mod, next to the .per?

**Vitruvius:** No. In a mod it belongs in `resources/_common/xs`, while the `.per` and the `.ai` lie in `resources/_common/ai`. A path from the one folder to the other, such as `..\ai\watch.xs`, does not work in a mod. In the `.per` write only the name: `(include "watch.xs")`.

---

### 10

> **They ask:** How does one XS file use the functions of another?

**Vitruvius:** With `include`, quotation marks and a semicolon:

```xs
include "river.xs";
```

There is no `#` before it. `#includeXS` belongs to the map, `(include "river.xs")` to an AI, and this form to XS itself.

---

### 11

> **They ask:** May the XS script of my AI give the AI extra gold?

**Vitruvius:** I advise against it. An AI's script runs only on the computer of the host. If it changes the game there, the games of the others could differ from his; I know of no source that calls it safe.

Let an AI's script only look and set goals. What changes the game belongs in the script of the map or the scenario, which runs for everyone.

---

### 12

> **They ask:** I painted a beach with one connection and then replaced the beach with water in a second one, but in DE there is no water.

**Vitruvius:** In DE a connection sees the ground as it was before all connections, so the second finds no beach. One line before the first connection brings back the old way:

```rms
<CONNECTION_GENERATION>
accumulate_connections
create_connect_land_zones 101 102 {
  default_terrain_replacement BEACH
  terrain_size GRASS 4 0
}
create_connect_land_zones 101 102 {
  replace_terrain BEACH WATER
  terrain_size BEACH 2 0
}
```

The lands with zone 101 and 102 stand at the two ends of the river.

---

### 13

> **They ask:** What files does a mod need if it has a map, a script and its own AI?

**Vitruvius:** These seven:

```
My Mod/
  info.json
  resources/_common/
    random-map-scripts/My Map.rms
    random-map-scripts/My Map.png     the icon
    xs/my_map.xs                      loaded by the map
    xs/my_ai.xs                       loaded by the AI
    ai/My AI.ai                       empty: it puts the name in the list
    ai/My AI.per                      the rules
```

The map names its script with `#includeXS my_map.xs`, the AI with `(include "my_ai.xs")`. If the AI needs no script, leave out `my_ai.xs`.

---

[Back to the list](README.md)
