# Good sense and advice, page 1 of 1

### 1

> **They ask:** I can't get through my friend's walls in our games, what do I bring?

**Vitruvius:** Engines, not swords. Against a Stone Wall with no upgrades, a Knight needs 540 blows, a Battering Ram 9 and a Trebuchet 3.

- **Castle Age:** bring rams, with soldiers beside them to chase off whoever comes out to break them.
- **Imperial Age:** let Trebuchets work from far away.
- **Any age:** look for the weakest place first. A Palisade Wall or a forgotten gap costs you nothing.

*Festina lente*: one honest breach is worth more than ten knights hitting stone.

---

### 2

> **They ask:** The enemy sends knights every game and I lose. Help!

**Vitruvius:** Answer with spears. A Pikeman costs 35 food and 25 wood, a Knight 60 food and 75 gold. Without upgrades a Pikeman needs 5 blows for a Knight, and a Knight 6 for a Pikeman, so the cheaper soldier holds his own.

They are slow, though: the Knight makes 1.35 tiles a second and the Pikeman only 1. Keep them near your villagers and let the horses come to you. Do not chase.

---

### 3

> **They ask:** Knights cost more, so they must beat pikemen, right?

**Vitruvius:** No. Price is not a promise. A Pikeman does 24 damage to a Knight at each blow, for he carries a bonus against riders, and 5 blows are enough. The Knight needs 6. What the Knight buys with his gold is speed: he chooses where to fight.

---

### 4

> **They ask:** Can my Pikemen catch a Scout Cavalry?

**Vitruvius:** No. The Scout Cavalry makes 1.2 tiles a second and the Pikeman 1. Guard the place he wants to reach instead of running after him.

---

### 5

> **They ask:** Every player should begin with three Town Centers. Which lines?

**Vitruvius:** Then `number_of_objects 3` is what you want, and here it is no mistake:

```rms
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  number_of_objects 3
  min_distance_to_players 0
  max_distance_to_players 14
}
```

I gave them 14 tiles of room, because three such buildings cannot stand on one spot. The land of each player must be large enough to hold them.

---

### 6

> **They ask:** Make stone walls weaker on my map please

**Vitruvius:** A Stone Wall has 1,080 hit points, so weaker means a smaller number. I chose 500, a little less than half:

```rms
<PLAYER_SETUP>
random_placement
effect_amount SET_ATTRIBUTE WALL ATTR_HITPOINTS 500
```

`SET_ATTRIBUTE` reaches the players' walls; `GAIA_SET_ATTRIBUTE` only those that belong to nobody. The Fortified Wall is another object, with 3,000, and needs a line of its own if you want it weaker too. I have not run this, so look at a wall in the game before you trust it.

---

### 7

> **They ask:** my ai builds barracks until all wood is gone

**Vitruvius:** It has no limit. If a rule asks only whether it can build, then every time there is wood, there is another Barracks. Count first:

```per
(defrule
	(building-type-count-total barracks < 2)
	(can-build barracks)
=>
	(build barracks)
)
```

`-total` also counts those still being built. Without it the AI orders a third while the second is only a foundation.

---

### 8

> **They ask:** I want the AI to train spearmen but not only spearmen

**Vitruvius:** Give them a ceiling, and the food left over goes to others:

```per
(defrule
	(unit-type-count-total spearman-line < 12)
	(can-train spearman-line)
=>
	(train spearman-line)
)

(defrule
	(unit-type-count-total spearman-line >= 6)
	(can-train archer-line)
=>
	(train archer-line)
)
```

Below six spearmen, only spearmen. From six to eleven, both. At twelve the first rule falls silent, and archers continue.

---

### 9

> **They ask:** Write an XS rule that tells everyone the minutes that have passed.

**Vitruvius:** ```xs
int minutesGone = 0;

rule tellMinutes
    active
    minInterval 60
    maxInterval 60
{
    minutesGone = minutesGone + 1;
    xsChatData("Minutes gone: %d", minutesGone);
}
```

One rule does both the counting and the telling, once a minute. If the message stood in a second rule with a shorter interval, it would repeat the same number until everyone begged for mercy.

---

### 10

> **They ask:** Give player 1 a hundred gold at the start with XS. Once!

**Vitruvius:** ```xs
rule firstGift
    active
    minInterval 1
{
    xsSetPlayerAttribute(1, cAttributeGold, xsPlayerAttribute(1, cAttributeGold) + 100.0);
    xsDisableSelf();
}
```

`xsDisableSelf()` is the word "once". Without it the rule would pay a hundred gold every second, and player 1 would be Crassus within the hour.

---

### 11

> **They ask:** How do you make sure a map you wrote makes sense?

**Vitruvius:** I read it once more as a player who has just arrived:

1. Do I have one Town Center, villagers and a scout?
2. Are food, wood, gold and stone near me, and do the mines belong to nobody?
3. Is every least distance smaller than its greatest?
4. Is there open ground left when the forests are counted?
5. Can I reach my enemy, or is there a dock if I cannot?

Then I compare my explanation with the script. If I say "seven gold", the script must say seven. What I cannot do is run the game, so the last test is yours.

---

### 12

> **They ask:** Is 70 percent forest too much?

**Vitruvius:** For most maps, yes. Seven tiles in ten would be trees, and towns, farms and mines must share the other three. It suits a map where players are meant to cut their way to each other, slowly.

For open play I would begin near 10 percent, in 10 or 12 clumps, and keep the woods away from the starts with `set_avoid_player_start_areas`.

---

### 13

> **They ask:** Make my map better.

**Vitruvius:** Gladly, but better for whom? A map for a quick duel wants open ground and near neighbours; one for long building wants walls of forest and rich mines.

Paste the script and tell me one thing: what annoys you most when you play it? I will begin there and leave the rest as it stands.

---

### 14

> **They ask:** Two players on the biggest map size, good idea?

**Vitruvius:** Only if you enjoy walking. A Knight makes 1.35 tiles a second, so 300 tiles take him about 3.7 minutes, and the enemy will have learned of it long before.

For two, take a small map. Keep the giants for eight players, or for a scenario where the journey is the story.

---

### 15

> **They ask:** Plan a scenario of the siege of Alesia for me, I play the Romans.

**Vitruvius:** You are Caesar, so let us keep the sides straight:

- **You (Romans):** a camp around the hill, with two rings of works. The inner one faces the town, the outer one faces the country.
- **Vercingetorix (computer):** inside the town on the hill, with many men and little food.
- **The relief army (computer, his ally):** comes from outside, later.

**The course of it**
1. Finish the inner ring before a timer ends.
2. The Gauls try to break out. Hold the ring.
3. The relief army arrives, and both attack at once. Your cavalry must choose where to help.

**Victory:** Vercingetorix can no longer fight. **Defeat:** the town and the relief army join hands.

The drama is that the besieger is himself besieged. Shall I write the triggers for the first part?

---

### 16

> **They ask:** My scenario has the player defend a town, but also attack it. My friend says it's confusing. Is he right?

**Vitruvius:** He is. A player needs one sentence to live by: "hold the town" or "take the town". Give each part its own.

If you want both, let them follow each other: first the town falls and the player escapes, then he returns with an army to take it back. The same walls serve twice, and the second time he knows where they are weak.

---

### 17

> **They ask:** Write me an AI rule: attack when I have 20 soldiers, and tell my allies.

**Vitruvius:** ```per
(defrule
	(military-population >= 20)
=>
	(attack-now)
	(chat-to-allies "Twenty men are ready. We march!")
	(disable-self)
)
```

The rule fires once, so your allies read the message once. If you want a new attack each time twenty men are gathered, a timer must bring the rule back, and the message with it.

---

### 18

> **They ask:** You gave me a map yesterday with 3 town centers each. I asked for a normal map.

**Vitruvius:** Then I blundered, and I am sorry. A normal map gives each player one. Inside `create_object TOWN_CENTER`, take out the line `number_of_objects 3`; everything else can stay.

If you paste the script, I will read the rest with a colder eye.

---

### 19

> **They ask:** Does 'min_distance_to_players 20' with 'max_distance_to_players 10' do something special?

**Vitruvius:** No, it asks for the impossible: at least 20 tiles away and at most 10. No tile can be both, so do not expect the object to appear. Write the smaller number after `min` and the larger after `max`.

---

### 20

> **They ask:** The game shows my villagers but no scout. Is that a bug in the game?

**Vitruvius:** Look at your script before you blame the game. Does it have a `create_object SCOUT` block? If not, that is the reason:

```rms
<OBJECTS_GENERATION>
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

If the block is there and the scout still hides, paste the script and I will look for him.

---

### 21

> **They ask:** is it worth building castles in my scenario if the enemy has only trebuchets

**Vitruvius:** A Castle has 4,800 hit points, and a Trebuchet needs 12 blows without upgrades. It also reaches 16 tiles, against the Castle's 8, so the Castle cannot answer.

So a Castle alone is a slow defeat. Give the player a few riders to strike the Trebuchets while they are unpacked, and the Castle becomes what it should be: a place to buy time.

---

[Back to the list](README.md)
