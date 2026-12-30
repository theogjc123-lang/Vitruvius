# Whole AI and XS files, page 1 of 1

### 1

> **They ask:** hey, for my campaign i need a bunch of farmers who mind their own business till the player ticks them off, then they come for him. but if he's nice to them they should be an ally who shares stuff. possible in ONE ai file?

**Vitruvius:** In one file, yes, and it has been done by a master. This is Lord Basse's AI for the Lithuanian villages in the second Jadwiga scenario. At first they only farm: all the gatherers go to food, and nobody attacks. When your scenario sends event 1 they become rebels, with barracks, stable, market and an army whose size depends on the difficulty. Should player 1 be their ally and they own a market, they answer the taunts for food (3), wood (4), gold (5) and stone (6), with a gift if they are rich enough and a signal if they are not.

> *[File of 25,629 characters, whole in the lesson itself.]*

- **Size.** 91 rules.
- **What your scenario must send.** It listens for events 1 and 2, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3, 10, 11, 12, 13, 14, 15, 16, 17 and 18, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.
- **What it trains.** `archer-line`, `militiaman-line`, `scout-cavalry-line`, `skirmisher-line`, `spearman-line` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

Send event 2 as well if you want the gifts. It starts timer 4, and no gift is given until that timer has run.

---

### 2

> **They ask:** I want a proper final boss AI. Late game, everything unlocked, relentless, but my little brother has to be able to beat it on the easy setting

**Vitruvius:** Then take the duel with Vytautas, from the third Jadwiga scenario, by Lord Basse. He sits still until event 1. After that he trains swordsmen, halberdiers, archers of both kinds, Leitis, knights, light cavalry and siege, and once ten soldiers stand idle and his town is quiet he strikes again: every 60 seconds on easy, 45 on moderate, 35 on hard.

The mercy for your brother lies in goal 3. On hard it opens at once, on moderate after four minutes, on easy after seven, and until it opens none of the men or horses are trained. Only the siege weapons ignore it. The size of the attacks also grows at 5, 10, 20 and 30 minutes, separately for each difficulty.

> *[File of 18,868 characters, whole in the lesson itself.]*

- **Size.** 77 rules.
- **What your scenario must send.** It listens for event 1, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **What it trains.** `archer-line`, `battering-ram-line`, `bombard-cannon`, `cavalry-archer-line`, `knight-line`, `militiaman-line`, `my-unique-unit-line`, `scout-cavalry-line`, `spearman-line` and `trebuchet`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

In the scripts `easy` is what the author's own notes call Standard. Test at that level before you hand it over.

---

### 3

> **They ask:** looking for an ai for a second enemy who only trains an army, no villagers no economy, joins the war when i say so

**Vitruvius:** Exactly the role of the Teutonic Order in the third Jadwiga scenario, by Lord Basse. There is no economy in it at all: seven kinds of soldier and siege engine, each with a limit for every difficulty. On event 2 the Order attacks at once, then looks for its next chance after 45, 30 or 20 seconds, and settles into an attack every 420, 360 or 320 seconds.

Feed it generously at the start. It has no income until the thirty-minute cheat wakes, and then it receives 1500 each of food, wood and gold.

> *[File of 10,638 characters, whole in the lesson itself.]*

- **Size.** 41 rules.
- **What your scenario must send.** It listens for event 2, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **What it trains.** `bombard-cannon`, `hand-cannoneer`, `knight-line`, `mangonel-line`, `militiaman-line`, `my-unique-unit-line` and `spearman-line`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

One oddity to know: nearly all the training rules run before the Order is woken, so it fills its ranks while it waits. The swordsmen on moderate alone wait for the event. I take that for a slip, though a harmless one.

---

### 4

> **They ask:** simplest possible AI that just attacks attacks attacks with whatever units i give it and gives up when its army is dead

**Vitruvius:** Four rules, and not a word wasted. Lord Basse wrote it for Muscovy in the third Jadwiga scenario. Every soldier is an attacker, and a fresh `attack-now` is given whenever timer 10 is not running, which is to say every five seconds. After event 3 arrives, the player resigns once two soldiers or fewer remain.

```per
; Jadwiga - Part III: Duel of the Dukes
; Player 5: Muscovy
; AI by Lord Basse

(defrule
	(true)
=>
	(set-strategic-number sn-wall-targeting-mode 1)
	(set-goal 1 0)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 90)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 60)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here
)

(defrule
	(event-detected trigger 3)
=>
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(military-population <= 2)
=>
	(resign)
)
```

- **Size.** 4 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.

Two cautions. It trains nothing, so give it the army yourself. And the usual advice is not to repeat `attack-now` so often in a large battle, because every order makes the men look for their road again; if the game stutters, lengthen the 5.

---

### 5

> **They ask:** my ai villagers and soldiers keep wandering off in the scenario editor, how do i make a player just STAND THERE

**Vitruvius:** Give that player this one. Its header says it was made with AIBuilder, and the third Jadwiga scenario uses it. The first rule sets every gathering percentage and drop-off distance to nothing, so the villagers have no work to walk to. The second does the same for explorers, attack groups and town size, so the soldiers have no errand. They will still answer an attack within ten tiles.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)
```

- **Size.** 5 rules.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.

The last three rules send signal 1, 2 or 3 to say which difficulty was chosen, so your triggers can add or remove units to match. Delete them if you have no use for that.

---

### 6

> **They ask:** Can you do an ally AI for a siege scenario? He should wake up when the player pays him, build up properly, and attack when I use taunt 31. I've tried twice and he just sits there :(

**Vitruvius:** Let us see how it was done in the siege of Vilnius, from the fourth Jadwiga scenario. Lord Basse's Vytautas is asleep until event 1, which the scenario sends once the tribute has been paid. Then he builds a full town and refuses to train soldiers until he has twenty civilians, so that he does not starve himself. His own first attack waits twenty minutes.

Taunt 31 is answered three ways. With more than 16 soldiers and a quiet town he attacks and sends signal 10; with too few, signal 11; if he is under attack himself, signal 12. Each signal can carry a line of speech, so your player always learns why.

> *[File of 24,496 characters, whole in the lesson itself.]*

- **Size.** 101 rules.
- **What your scenario must send.** It listens for event 1, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3, 10, 11, 12 and 13, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 6 and 7. Change these to fit the seats in your own scenario.
- **What it trains.** `cavalry-archer-line`, `knight-line`, `my-unique-unit-line`, `scout-cavalry-line`, `spearman-line` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

If yours just sits there, look first at that wake-up. A file like this does nothing until your scenario fires an **AI Script Goal** effect with the number the script is listening for.

---

### 7

> **They ask:** ai for a city thats under siege pls, it shouldnt attack anyone just keep making a few defenders

**Vitruvius:** Short and sensible: this is Lord Basse's city of Vilnius, from the fourth Jadwiga scenario. The people do not gather and the soldiers do not march. From the fifth minute it keeps up to 16 spearmen, 8 archers and 6 knights, replacing whoever falls, and that is all.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 3: Vilnius (Ally)
; AI by Lord Basse

; Mostly immobile, but trains some defending soldiers to help the player * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * 

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(set-difficulty-parameter ability-to-maintain-distance 60)
	(set-difficulty-parameter ability-to-dodge-missiles 60)
	(disable-self)
)

(defrule
	(game-time greater-or-equal 120)
=>
	(set-strategic-number sn-minimum-town-size 10)
	(set-strategic-number sn-maximum-town-size 10)
	(disable-self)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total spearman-line < 16)
	(can-train spearman-line)
=>
	(train spearman-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total archer-line < 8)
	(can-train archer-line)
=>
	(train archer-line)
)

(defrule
	(game-time greater-or-equal 300)
	(unit-type-count-total knight-line < 6)
	(can-train knight-line)
=>
	(train knight-line)
)
```

- **Size.** 6 rules.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.

It gathers nothing, so the city needs resources in store or a tribute from your triggers. When the coffers are empty the replacements stop, which may be just the drama you want.

---

### 8

> **They ask:** The enemy camp in my scenario is supposed to be patrolling guards, but if you poke one they chase you across the ENTIRE map. how do I stop it

**Vitruvius:** With one number. This is the passive Teutonic Order from the fourth Jadwiga scenario, which Lord Basse based on the standard immobile AI. Nobody works, nobody attacks, and the line that answers you is `sn-maximum-patrol-distance 7`: a patrolling soldier who goes further than seven tiles from his path turns back to it.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 5: The Teutonic Order (passive enemy)
; AI by Lord Basse, based on FE Immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(set-strategic-number sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)
```

- **Size.** 5 rules.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.

If you already have an AI for that camp, you need only copy that one line into it.

---

### 9

> **They ask:** Vitruvius I have an idea. An enemy that raids by day once, and then after sunset attacks every single night. The scenario handles the darkness, I just need the brain

**Vitruvius:** What an excellent idea, and you share it with Lord Basse. These are his Teutonic Raiders from the siege of Vilnius, in the fourth Jadwiga scenario. Event 2 wakes them. The daylight attack comes after 500, 420 or 360 seconds, by difficulty, with a second blow two minutes later on all but the easy setting. Event 4 announces nightfall. Then goal 3 changes, the next attack is allowed after two minutes, and thereafter one comes every 18 minutes: once a night, says the author's note.

Their end is tidy too. With no town centre, five soldiers or fewer and five civilians or fewer, they pull down their own buildings and resign twenty seconds later, so nobody has to hunt for the last hut.

> *[File of 23,492 characters, whole in the lesson itself.]*

- **Size.** 96 rules.
- **What your scenario must send.** It listens for events 2 and 4, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1 and 2. Change these to fit the seats in your own scenario.
- **What it trains.** `archer-line`, `hand-cannoneer`, `knight-line`, `mangonel-line`, `spearman-line` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

The 1080 seconds belong to that scenario's night. Set the number to the length of a full day in yours.

---

### 10

> **They ask:** yo need an ai that scouts around first and then on a trigger ALL units rush player 1

**Vitruvius:** Here it is in six rules: the aggressive Teutonic Order of the fourth Jadwiga scenario, by Bassi, edited by Lord Basse. Three explorers go out at the start. Event 3 calls them home, and five seconds later every soldier is sent against player 1, with the order repeated every ten seconds.

```per
; Jadwiga - Part IV: The Siege of Vilnius
; Player 7: The Teutonic Order (Aggressive)
; AI by Bassi, edited by Lord Basse

;Dodging projectiles
(defrule
	(true)
=>
	(set-difficulty-parameter ability-to-maintain-distance 20)
	(set-difficulty-parameter ability-to-dodge-missiles 20)
)
;military 
(defrule
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 60) ; previously 100, but this makes kiting a bit harder
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 80)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-wall-targeting-mode 1)
	(set-strategic-number sn-do-not-scale-for-difficulty-level 1)
	(disable-self)
)
(defrule
	(event-detected trigger 3)
=>
	(enable-timer 1 5)
	(disable-self)
)
(defrule
	(timer-triggered 1)
=>
	(set-strategic-number sn-percent-attack-soldiers 100)
	(set-strategic-number sn-focus-player-number 1)
	(set-strategic-number sn-target-player-number 1)
	(attack-now)
	(disable-timer 1)
	(enable-timer 1 10)
)
;SCOUTING
(defrule
    (true)
=>
    (set-strategic-number sn-total-number-explorers 3)
    (disable-self)
)
(defrule
    (event-detected trigger 3)
=>
    (set-strategic-number sn-total-number-explorers 0)
    (disable-self)
)
```

- **Size.** 6 rules.
- **What your scenario must send.** It listens for event 3, sent by an **AI Script Goal** effect carrying that number.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

One number promises more than it gives. `sn-enemy-sighted-response-distance` is set to 80, but its usual ceiling is 50 tiles.

---

### 11

> **They ask:** is there a way for the AI to notice when a player types a taunt number in chat and then trigger something in my scenario?? like a secret password

**Vitruvius:** There is, and it makes a splendid password. This little AI, made with AIBuilder and used in the fifth Jadwiga scenario, keeps its player standing still. After event 42 it forgets any earlier shout of taunt 14 from player 1 and begins to listen. When player 1 next types 14, it sends signal 42, and your trigger picks that up with the AI Signal condition.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(set-goal 1 0)
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
=>
	(acknowledge-taunt 1 14)
	(set-goal 1 1)
	(disable-self)
)

(defrule
	(goal 1 1)
	(taunt-detected 1 14)
=>
	(set-signal 42)
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 42, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.

Change both 14s to choose another password. The clearing step matters: without `acknowledge-taunt`, a 14 typed ten minutes earlier would open the door at once.

---

### 12

> **They ask:** need a cavalry ally for the steppe. like a khan who owes you a favour. should get stronger when a certain enemy is beaten

**Vitruvius:** A khan who owes you a favour: that is Tokhtamysh, from the fifth Jadwiga scenario, by Lord Basse. Event 1 wakes him. He raises Keshiks, pikemen, cavalry archers and steppe lancers, but only while he has ten civilians to pay for them. He fights player 6 first, then player 7. When player 7 resigns he receives 4000 each of wood, gold and food, and grows formidable. He also heeds taunt 31, and he tells you by signals 100, 101 and 102 whether he is attacking, too weak, or under siege himself.

> *[File of 25,672 characters, whole in the lesson itself.]*

- **Size.** 107 rules.
- **What your scenario must send.** It listens for event 1, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3, 100, 101, 102 and 103, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 6, 7 and 8. Change these to fit the seats in your own scenario.
- **What it trains.** `cavalry-archer-line`, `my-unique-unit-line`, `spearman-line`, `steppe-lancer-line`, `trebuchet` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

If he is still in the Castle Age after thirty minutes, he sells what he can spare to pay for the Imperial Age. A small thing, and it saves many a long game.

---

### 13

> **They ask:** My allied village AI is supposed to send tribute when I taunt for it, but it never sends ANYTHING. I based it on the official campaign one with the Ruthenian villages. What did I do wrong?

**Vitruvius:** Perhaps nothing. The fault is in the original. This is the file as it stands: the Ruthenian Villages, player 4 of the fifth Jadwiga scenario, by Lord Basse.

Every rule that gives or refuses tribute requires `(timer-triggered 4)`. The only places that start timer 4 are inside those same rules. Timers begin switched off, so the first gift waits for a timer that only the first gift can start. Nobody ever goes through the door, because each is waiting for the other.

> *[File of 26,915 characters, whole in the lesson itself.]*

- **Size.** 104 rules.
- **What your scenario must send.** It listens for event 2, sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114 and 115, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 6, 7 and 8. Change these to fit the seats in your own scenario.
- **What it trains.** `archer-line`, `militiaman-line`, `my-unique-unit-line`, `scorpion-line`, `spearman-line` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

**The mending.** Add this rule just before the tribute rules, so that the timer has a beginning:

```per
(defrule
	(goal 1 1)
=>
	(enable-timer 4 10)
	(disable-self)
)
```

Then look at the numbers of the taunts. The gifts answer 4, 5, 6 and 7 for food, wood, gold and stone, but the four refusals listen for 3, 4, 5 and 6, and the refusal for want of a castle listens for 6. Make them agree: 4, 5, 6 and 7 for the four, and 7 for the castle. I found this by reading, not by playing, so try it before you rely on it.

---

### 14

> **They ask:** enemy with trade carts i can raid, and light cav everywhere. also its ok if the player pokes them early but if he doesnt they should attack by themselves after like 15-20 min

**Vitruvius:** The Crimean Tatars will suit you, from the fifth Jadwiga scenario, by Lord Basse. Their army sleeps until event 9 or until the clock runs out, whichever comes first: 20 minutes on easy, 17 and a half on moderate, 15 on hard. Then they attack at once and keep at it. Light cavalry, cavalry archers, steppe lancers and Keshiks fill the ranks, and up to six trade carts go about their business for you to rob. Event 10 ends the trade and removes the carts.

> *[File of 26,214 characters, whole in the lesson itself.]*

- **Size.** 105 rules.
- **What your scenario must send.** It listens for events 1, 9 and 10, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 3 and 4. Change these to fit the seats in your own scenario.
- **What it trains.** `cavalry-archer-line`, `my-unique-unit-line`, `scout-cavalry-line`, `steppe-lancer-line`, `trade-cart` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

They are beaten when both the town centre and the castle are gone; they then clear away their buildings and resign twenty seconds later.

---

### 15

> **They ask:** big one: enemy fortress AI that at some point starts building a WONDER and pulls its workers off everything else to do it. kill the wonder = he surrenders

**Vitruvius:** A big one indeed, and it exists: Kazikermen, player 7 of the fifth Jadwiga scenario, by Lord Basse. For most of the game it is a fierce steppe town whose attacks grow larger as time passes. At event 3 the Wonder begins. Goal 5 stops the ordinary building, goal 7 sends the trade carts away, and the share of builders rises to 20, 40 or 80 percent by difficulty. Event 11 says the work is done and life returns to normal. After event 13, if no Wonder stands, it sends signal 10 and resigns twenty seconds later.

> *[File of 27,925 characters, whole in the lesson itself.]*

- **Size.** 108 rules.
- **What your scenario must send.** It listens for events 1, 3, 11 and 13, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3 and 10, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 3 and 4. Change these to fit the seats in your own scenario.
- **What it trains.** `battering-ram-line`, `camel-line`, `cavalry-archer-line`, `mangonel-line`, `my-unique-unit-line`, `steppe-lancer-line`, `trade-cart` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

**Two slips to mend in your own copy.** The third rule for onagers says `(difficulty == moderate)` where it surely meant `hard`; as written, the hardest setting trains none at all. And the rule that builds houses asks for `(goal 1 1)`, but nothing in the file ever sets goal 1, so that rule never runs. Delete that one line from it. I found both by reading, so watch a game to be certain.

---

### 16

> **They ask:** i want the enemy to PRETEND to give up. everyone cheers. then he comes back for a last battle. can you do that

**Vitruvius:** Treachery! I approve, on the stage at least. This is the Golden Horde, player 8 of the fifth Jadwiga scenario, by Lord Basse, and the author's own heading for it is "Feigned resignation". On event 5 the Horde destroys its town centre, villagers, stables, ranges and towers and stands still, so it looks finished. Event 6 is the return: every soldier attacks, and the order is repeated every five seconds. Event 7 halts them again, for the retreat.

Before all that it is an ordinary dangerous enemy, woken by event 4, or by event 12 when a Wonder is finished.

> *[File of 18,295 characters, whole in the lesson itself.]*

- **Size.** 58 rules.
- **What your scenario must send.** It listens for events 4, 5, 6, 7 and 12, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1. Change this to fit the seats in your own scenario.
- **What it trains.** `cavalry-archer-line`, `my-unique-unit-line`, `steppe-lancer-line`, `trebuchet` and `villager`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

The script supplies the behaviour; the speeches and the cheering belong to your triggers. Send event 5 together with the message of surrender, or the trick will show.

---

### 17

> **They ask:** garrison ai? like they stay in the castle area but notice you from a bit further than normal

**Vitruvius:** Two rules will do it. This immobile AI, made with AIBuilder, holds player 2 in the sixth Jadwiga scenario. Someone has raised `sn-enemy-sighted-response-distance` to 20 and noted beside it that the usual figure is 10, so the garrison answers an attack from twice as far. A second line keeps any patrol within seven tiles of its path.

```per
;Generate with AIBuilder
;Ai that's always immobile

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 20)	; normally 10
	(set-strategic-number sn-maximum-patrol-distance 7) ; prevent patrols from chasing the player too far
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)
```

- **Size.** 2 rules.

Move the 20 up or down by five and try it. That one number is the whole character of the garrison.

---

### 18

> **They ask:** Is it possible that destroying an enemy's barracks actually makes his army smaller? Feels like razing buildings never matters against the AI

**Vitruvius:** It matters against this one. Prussia, player 3 of the sixth Jadwiga scenario, by Lord Basse, counts its own buildings before it decides how many men to keep. With two stables or more it wants 10, 15 or 20 knights by difficulty; with one, only 5. With three barracks it wants 15, 20 or 25 pikemen; with fewer, 7. With three archery ranges it wants 10, 15 or 20 crossbowmen; with fewer, 5. Every building you burn is felt in the field.

It also breathes: three minutes of training, three minutes of rest. Event 1 stops everything, and event 6 opens the last battle.

> *[File of 9,045 characters, whole in the lesson itself.]*

- **Size.** 32 rules.
- **What your scenario must send.** It listens for events 1 and 6, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2 and 3, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **What it trains.** `archer-line`, `knight-line` and `spearman-line`.
- **It cheats.** Some rules give it resources with `cc-add-resource`. Remove those if you want a poor but honest opponent.

Learn this pattern before any other in the file: `(unit-type-count-total stable greater-or-equal 2)` beside a training rule.

---

### 19

> **They ask:** three armies standing around a battlefield, frozen, and each one charges on its own trigger. do i need three completely different ai scripts?

**Vitruvius:** Three files, but one script. Look at how Lord Basse did it for the final battle of the sixth Jadwiga scenario: the Mercenaries, the Lizard Union and the Polish Army are the same text except for the name at the top and one number. The Mercenaries wait for event 3, the Lizard Union for event 7, the Poles for event 4. Until then nobody moves. When the call comes they attack at once, again after 30 seconds, and then every 20, 12 or 5 seconds by difficulty.

**`Jadwiga-scn6 player 4.per`**

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 4: Mercenaries (Ally)
; AI by Lord Basse

; Starts out immobile, becomes aggressive for the final battle

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

; Hey ho, let's go!

(defrule
	(event-detected trigger 3) ; battle begins
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 25)
	(set-strategic-number sn-enemy-sighted-response-distance 20)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 1 30)
)

(defrule
	(timer-triggered 1)
	(difficulty == easy)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 20)
)

(defrule
	(timer-triggered 1)
	(difficulty == moderate)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 12)
)

(defrule
	(timer-triggered 1)
	(difficulty == hard)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 5)
)
```

**`Jadwiga-scn6 player 6.per`**

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 6: The Lizard Union (Potential enemy)
; AI by Lord Basse

; Starts out immobile, becomes aggressive for the final battle

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

; Hey ho, let's go!

(defrule
	(event-detected trigger 7) ; battle begins
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 25)
	(set-strategic-number sn-enemy-sighted-response-distance 20)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 1 30)
)

(defrule
	(timer-triggered 1)
	(difficulty == easy)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 20)
)

(defrule
	(timer-triggered 1)
	(difficulty == moderate)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 12)
)

(defrule
	(timer-triggered 1)
	(difficulty == hard)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 5)
)
```

**`Jadwiga-scn6 player 7.per`**

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 7: Polish Army (Ally)
; AI by Lord Basse

; Starts out immobile, becomes aggressive for the final battle

(defrule ;villagers
	(true)
=>
	(set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0) 
	(disable-self)
)
(defrule ;military
	(true)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
	(set-strategic-number sn-minimum-town-size 0)
	(set-strategic-number sn-maximum-town-size 0)
	(disable-self)
)

(defrule
	(true)
	(difficulty == easy)
	=>
	(set-signal 1)
	(disable-self)
)

(defrule
	(true)
	(difficulty == moderate)
	=>
	(set-signal 2)
	(disable-self)
)

(defrule
	(true)
	(difficulty == hard)
	=>
	(set-signal 3)
	(disable-self)
)

; Hey ho, let's go!

(defrule
	(event-detected trigger 4) ; battle begins
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 25)
	(set-strategic-number sn-enemy-sighted-response-distance 20)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 1 30)
)

(defrule
	(timer-triggered 1)
	(difficulty == easy)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 20)
)

(defrule
	(timer-triggered 1)
	(difficulty == moderate)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 12)
)

(defrule
	(timer-triggered 1)
	(difficulty == hard)
=>
	(disable-timer 1)
	(attack-now)
	(enable-timer 1 5)
)
```

Write one, prove it, and only then copy it. Three players with three numbers are easy to mend; three players with three different scripts are not.

---

### 20

> **They ask:** can an AI sit still and then 30 sec after i fire a trigger go absolutely berserk

**Vitruvius:** It can. This is the Teutonic Order of the sixth Jadwiga scenario, by Lord Basse, and it works in three clear stages kept in goal 1. At 0 it stands still. Event 42 makes it 1, and a timer of 30 seconds begins. When that rings the goal becomes 2 and every soldier attacks, with the order renewed every five seconds.

```per
; Jadwiga - Part VI: The Fruits of Her Labor
; Player 5: The Teutonic Order (Aggressive Enemy)
; AI by Lord Basse

(defrule
	(true)
	=>
	(set-goal 1 0)
	(disable-self)
)

(defrule
	(event-detected trigger 42)
	=>
	(set-goal 1 1)
	(disable-self)
)


(defrule		; keeps the AI immobile at the start
	(goal 1 0)
=>
        (set-strategic-number sn-maximum-food-drop-distance 0)
	(set-strategic-number sn-maximum-wood-drop-distance 0)
	(set-strategic-number sn-maximum-gold-drop-distance 0)
	(set-strategic-number sn-maximum-hunt-drop-distance 0)
	(set-strategic-number sn-maximum-stone-drop-distance 0)
	(set-strategic-number sn-food-gatherer-percentage 0)
	(set-strategic-number sn-wood-gatherer-percentage 0)
	(set-strategic-number sn-gold-gatherer-percentage 0)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(set-strategic-number sn-cap-civilian-explorers 0)
	(set-strategic-number sn-percent-civilian-explorers 0)
)

(defrule
	(goal 1 0)
=>
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-hits-before-alliance-change 25)
	(set-strategic-number sn-number-explore-groups 0)
	(set-strategic-number sn-percent-attack-soldiers 0)
	(set-strategic-number sn-task-ungrouped-soldiers 0)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-enemy-sighted-response-distance 10)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-relic-return-distance 0)
)

(defrule 		; makes the AI go aggressive after a while
	(goal 1 1)
	=>
	(enable-timer 1 30)
	(disable-self)
)

(defrule
	(goal 1 1)
	(timer-triggered 1)
=>
	(enable-timer 10 5)
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(set-goal 1 2)
	(disable-self)
)

(defrule
	(up-timer-status 10 != timer-running); Promi was here
	(goal 1 2)
=>
	(set-strategic-number sn-total-number-explorers 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 42)
	(set-strategic-number sn-minimum-attack-group-size 2)
	(set-strategic-number sn-maximum-attack-group-size 20)
	(set-strategic-number sn-percent-attack-soldiers 100)
	(attack-now)
	(enable-timer 10 5); Promi was here
)
```

- **Size.** 7 rules.
- **What your scenario must send.** It listens for event 42, sent by an **AI Script Goal** effect carrying that number.

The thirty seconds are in `(enable-timer 1 30)`. Keep that number long enough for your warning message to be read, and no longer.

---

### 21

> **They ask:** Salve! I'd like an ally who fights beside me from the first minute, goes for town centers first, obeys my attack taunt, and joins a scripted last battle at the end. Too much?

**Vitruvius:** *Salve!* Not too much; Lord Basse has written precisely that man. It is Vytautas, player 8 of the sixth Jadwiga scenario. He attacks from the first minute and again every minute while he has ten soldiers. He gives enemy town centres the highest priority, and each time player 3 loses one he halts his men briefly and lets them choose anew. Taunt 31 sends him in at once if he has more than 16 soldiers and is not himself under attack.

Event 2 ends this part: he stops attacking and stands still. Event 5 opens the last battle, in which he charges again and again. If only one soldier is left to him between the two, he resigns.

> *[File of 23,859 characters, whole in the lesson itself.]*

- **Size.** 86 rules.
- **What your scenario must send.** It listens for events 2, 5, 10, 11 and 250, each sent by an **AI Script Goal** effect carrying that number.
- **What it tells your scenario.** It sends signals 1, 2, 3, 4, 20, 21, 22 and 23, read with the **AI Signal** condition. Signals 1, 2 and 3 report easy, moderate and hard.
- **Players named by number.** 1, 2 and 3. Change these to fit the seats in your own scenario.
- **What it trains.** `cavalry-archer-line`, `knight-line`, `my-unique-unit-line`, `scout-cavalry-line`, `spearman-line`, `trebuchet` and `villager`.

Events 10 and 11 turn him to another target. In that story they are Soldau Castle and then Prussia again, so put your own player numbers in their place.

---

### 22

> **They ask:** ok weird question. someone told me theres a working TETRIS inside aoe2. i want to see the actual script. all of it

**Vitruvius:** Not weird at all: it is one of the finest pieces of XS I know, and here is all of it. The board is kept in arrays, 40 rows by 10 with the lower 20 visible. The heart is `update()`, near the end. Once each tick it does one thing the player asked for (move, turn, drop or hold) and then lets the piece fall. Clearing 1, 2, 3 or 4 lines pays 100, 300, 500 or 800 times the level, and a second four straight after the first pays half as much again.

The script draws nothing itself. Triggers in the scenario ask it questions such as `canRenderTile`, and they swap invisible objects for warriors according to the answer.

> *[File of 61,934 characters, whole in the lesson itself.]*

By itself this will not give you the game. It needs the scenario made to call it, which was built in Python and is published in the same project under the GPL, version 3. The author's instructions are to play it at eight times speed, with the "Select All" hotkeys as the controls.

---

### 23

> **They ask:** for return of rome, i want player 1 to start with basically every tech and player 2 to be weaker. for a scenario. can xs do that at the start of the game

**Vitruvius:** It can, and here is a pair of files that does it. The large one is a library with three functions: `research(p)` strengthens a player, `nerf(q)` weakens one, and `convert(r)` makes a player's units open to conversion. The small one is the script you attach. It includes the library and, within the first second, calls `research(1)` and `nerf(2)`.

The files do not name their author. The project is called AOE2SuperXS and gives its work to everybody under CC0.

**`AlltechFunctionROR.xs`**

> *[File of 82,102 characters, whole in the lesson itself.]*

**`RORTest.xs`**

```xs
include "./AlltechFunctionROR.xs";
void main(){
if(xsGetGameTime()<=1){
//header
research(1);
nerf(2);
//p1 hero
//p1 train
xsChatData("Research complete");
}
else{
xsChatData("Already researched");
}
}
```

Keep the two in the same folder, and start the improved player in the Dark Age: the project's own note insists on it. `nerf` refuses player 1, so put the human there or change that test.

---

### 24

> **They ask:** how do i make like OP hero units with xs. 1100 hp, long range, fast, the whole package. a complete script pls not a snippet

**Vitruvius:** The whole package, in one complete script. It is called Bannerlord, from the AOE2SuperXS project (CC0; the author is not named). For player 1 it remakes four heroes: Genghis Khan (731) and Qutlugh (1769) as mounted archers, El Cid (824) and Joan of Arc (629) as knights. All have 1100 hit points and speed 1.7; the archers reach 20 tiles with 60 pierce attack, and the knights strike for 100.

Read the lines with `3*256+60` closely. Armour and attack come in classes, and one number carries both: the class times 256, plus the amount. Class 3 is pierce and class 4 is melee. The `cShown…` lines beside them only change what the panel displays, so keep the two in step.

```xs
include "./AlltechFunction.xs";
void main(){
if(xsGetGameTime()<=1){
//header
research(1);
nerf(2);
//p1 hero
//malecavarcher
xsEffectAmount(cSetAttribute,731,cHitpoints,1100,1);
xsEffectAmount(cSetAttribute,731,cMovementSpeed,1.7,1);
xsEffectAmount(cSetAttribute,731,cAccuracyPercent,100,1);
xsEffectAmount(cSetAttribute,731,cMaxRange,20,1);
xsEffectAmount(cSetAttribute,731,cMinimumRange,0,1);
xsEffectAmount(cSetAttribute,731,cShownRange,20,1);
xsEffectAmount(cSetAttribute,731,cSearchRadius,20,1);
xsEffectAmount(cSetAttribute,731,cLineOfSight,20,1);
xsEffectAmount(cSetAttribute,731,cArmor,3*256+60,1);
xsEffectAmount(cSetAttribute,731,cArmor,4*256+50,1);
xsEffectAmount(cSetAttribute,731,cShownMeleeArmor,50,1);
xsEffectAmount(cSetAttribute,731,cShownPierceArmor,60,1);
xsEffectAmount(cSetAttribute,731,cAttack,3*256+60,1);
xsEffectAmount(cSetAttribute,731,cShownAttack,60,1);
xsEffectAmount(cSetAttribute,731,cAttackReloadTime,1,1);
//femalecavarcher
xsEffectAmount(cSetAttribute,1769,cHitpoints,1100,1);
xsEffectAmount(cSetAttribute,1769,cMovementSpeed,1.7,1);
xsEffectAmount(cSetAttribute,1769,cAccuracyPercent,100,1);
xsEffectAmount(cSetAttribute,1769,cMaxRange,20,1);
xsEffectAmount(cSetAttribute,1769,cMinimumRange,0,1);
xsEffectAmount(cSetAttribute,1769,cShownRange,20,1);
xsEffectAmount(cSetAttribute,1769,cSearchRadius,20,1);
xsEffectAmount(cSetAttribute,1769,cLineOfSight,20,1);
xsEffectAmount(cSetAttribute,1769,cArmor,3*256+60,1);
xsEffectAmount(cSetAttribute,1769,cArmor,4*256+50,1);
xsEffectAmount(cSetAttribute,1769,cShownMeleeArmor,50,1);
xsEffectAmount(cSetAttribute,1769,cShownPierceArmor,60,1);
xsEffectAmount(cSetAttribute,1769,cAttack,3*256+60,1);
xsEffectAmount(cSetAttribute,1769,cShownAttack,60,1);
xsEffectAmount(cSetAttribute,1769,cAttackReloadTime,1,1);
//maleknight
xsEffectAmount(cSetAttribute,824,cHitpoints,1100,1);
xsEffectAmount(cSetAttribute,824,cMovementSpeed,1.7,1);
xsEffectAmount(cSetAttribute,824,cLineOfSight,20,1);
xsEffectAmount(cSetAttribute,824,cArmor,3*256+60,1);
xsEffectAmount(cSetAttribute,824,cArmor,4*256+50,1);
xsEffectAmount(cSetAttribute,824,cShownMeleeArmor,50,1);
xsEffectAmount(cSetAttribute,824,cShownPierceArmor,60,1);
xsEffectAmount(cSetAttribute,824,cAttack,4*256+100,1);
xsEffectAmount(cSetAttribute,824,cShownAttack,100,1);
//femaleknight
xsEffectAmount(cSetAttribute,629,cHitpoints,1100,1);
xsEffectAmount(cSetAttribute,629,cMovementSpeed,1.7,1);
xsEffectAmount(cSetAttribute,629,cLineOfSight,20,1);
xsEffectAmount(cSetAttribute,629,cArmor,3*256+60,1);
xsEffectAmount(cSetAttribute,629,cArmor,4*256+50,1);
xsEffectAmount(cSetAttribute,629,cShownMeleeArmor,50,1);
xsEffectAmount(cSetAttribute,629,cShownPierceArmor,60,1);
xsEffectAmount(cSetAttribute,629,cAttack,4*256+100,1);
xsEffectAmount(cSetAttribute,629,cShownAttack,100,1);
//p1 train
xsChatData("Research complete");
}
else{
xsChatData("Already researched");
}
}
```

The first line includes `AlltechFunction.xs`, a very large file from the same project, which provides `research` and `nerf`. If you want the heroes alone, remove that line and the two calls beneath `//header`.

---

### 25

> **They ask:** Is there any way to send commands to a scenario WHILE it's running? I'm sick of restarting the game every time I want to test one function

**Vitruvius:** There is a way, and it is ingenious. An XS script can read and write small files. So these two let a program outside the game leave a letter, and the game opens it every three seconds. They come with the xs-check project, under the GPL, version 3.

`xslc_core.xs` is the post office: it reads the name of a function and its values, then runs that function on the tick requested. `starter.xs` holds two functions you can call that way, one to give resources and one to print a message. Your own go beside them.

**`xslc_core.xs`**

> *[File of 8,307 characters, whole in the lesson itself.]*

**`starter.xs`**

```xs
include "xslc_core.xs";

int typesString = -1;

void _sendRes(float amount = 0, int type = -1, int player = -1) {
    if(amount == 0)
        return;
    
    if(type == -1)
        return;
    
    string msg = ">>> Given " +amount+ " "+xsArrayGetString(typesString, type)+" to ";

    if(player != -1)
        msg = msg + "player " + player;
    else
        msg = msg + "all players";

    xsEffectAmount(cModResource, type, cAttributeAdd, amount, player);

    xsChatData(msg);
}

void sendResources(int _ = -1) {
    int player = getInt("player");
    _sendRes(getFloat("food"), cAttributeFood, player);
    _sendRes(getFloat("wood"), cAttributeWood, player);
    _sendRes(getFloat("stone"), cAttributeStone, player);
    _sendRes(getFloat("gold"), cAttributeGold, player);
}

void sendMessage(int _ = -1) {
    static int l = 0;
    string msg = getString("message");
    if(msg == "")
        return;

    msg = ">>> "+msg;
    if(l%2 == 0)
        msg = "<GREY>"+msg;

    xsChatData(msg);
}

rule _starter__main
    active
    runImmediately
    highFrequency
    priority 1000
{
    typesString = xsArrayCreateString(4, "", "typeString");
    xsArraySetString(typesString, cAttributeFood, "food");
    xsArraySetString(typesString, cAttributeWood, "wood");
    xsArraySetString(typesString, cAttributeStone, "stone");
    xsArraySetString(typesString, cAttributeGold, "gold");
    xsDisableSelf();
}
```

You still need the outside program that writes the letters; these files are only the half that lives in the game. And two parts are unsound. The author marks vectors as "CURRENTLY BROKEN", and the array for true-or-false values is resized with the function meant for integers. Use numbers and text, and leave the rest.

---

### 26

> **They ask:** what number do i put for the button position when moving a tech or unit to another building?? the grid makes no sense, i set 0 and 1 and they go to the same place

**Vitruvius:** They do go to the same place, and you are not the first to be vexed by it. This little file by Anton Yashchenko (MIT License) gives every slot a name and draws the grid as the game really behaves. The first page runs from 1 to 14, the second from 15 to 28, and 0 is only another way of saying 1.

> *[File of 5,013 characters, whole in the lesson itself.]*

Include it in your script and write `DEButtonSlot_C0` for the first button rather than a bare number. The reader who thanks you will be yourself, next month.

---

### 27

> **They ask:** Can I make any unit able to garrison others, or build things, or transform? I heard about "traits" but can't find a list anywhere

**Vitruvius:** You heard rightly. A unit's traits are one number made by adding flags together: 1 lets it carry others, 4 lets it raise a building, 8 lets it change into something else, 16 gives it the Auto Scout button. Anton Yashchenko has gathered what is known into this file (MIT License), and I admire him for writing "Unknown effect" wherever he did not know.

> *[File of 7,330 characters, whole in the lesson itself.]*

Because the flags add, a unit that carries troops and scouts by itself has 1 + 16 = 17. For building and transforming you must also name the result in the trait piece attribute, `cTraitPiece`.

---

[Back to the list](README.md)
