# scenario_practice_v1, page 3 of 5

### 139

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=10)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=30)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=2)
> ```
>
> When does the game end?

**Vitruvius:** After 151 seconds, that is 2 minutes and 31 seconds.

"Pay" adds 2 every 30 seconds. To reach 10 it must run 5 times, for 4 times give only 8: 5 x 30 = 150. "End" stands **above** "Pay", so in second 150 it has already looked, and sees the new number one second later.

---

### 140

> **They ask:** What is POWER after 35 seconds?
>
> ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=0)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=30)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=5)
> ```

**Vitruvius:** 5. The effects of a trigger run one after the other, from the top: 0, then 0, then 5. In the other order it would be 10.

---

### 141

> **They ask:** When does the message "The gate opens." appear?
>
> **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 15 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 120 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 45 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."

**Vitruvius:** After 180 seconds, that is 3 minutes.

Each timer begins when its trigger is switched on. "First" is done after 15 seconds and wakes "Second", which waits 120 more; then "Third" waits 45: 15 + 120 + 45 = 180.

---

### 142

> **They ask:** How do I put a belt of pine forest, 4 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 4:
        tile.terrain_id = TerrainId.FOREST_PINE
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 4 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 143

> **They ask:** **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 60 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 300 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"
>
> How many spearmen appear in all?

**Vitruvius:** 5.

"Wave" runs every 60 seconds until "Halt" switches it off after 300. In second 300 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 144

> **They ask:** Player 2 must not be able to train battering rams and monks, and not build siege workshops.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[2]
player.disabled_units = [UnitInfo.BATTERING_RAM.ID, UnitInfo.MONK.ID]
player.disabled_buildings = [BuildingInfo.SIEGE_WORKSHOP.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 145

> **They ask:** When my king stands on the old stone, a hidden door should open in the wall of player 2.

**Vitruvius:** The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.

**1. "Secret door"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 59, 19 to 61, 21
- Effect: Remove Object: Object Stone Wall, Source Player Player 2, Area from 39, 40 to 41, 40
- Effect: Change View: Quantity 2, Source Player Player 1, Location 40, 40
- Effect: Send Chat: Source Player Player 1, Message "Stone grinds on stone."

The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.

---

### 146

> **They ask:** Python script for a winding river through the middle of my scenario map (144 tiles), with 1 ford please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 144
fords = [72]
for tile in mm.terrain:
    middle = 72 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 2.5:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 4:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the ford. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 147

> **They ask:** An archer and a king stand in the area, nobody else. Does the gate open?
>
> **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."

**Vitruvius:** Yes. The trigger asks for: (monk or archer), and in any case the king. The `Or` joins only its two neighbours. What stands without a joint must always be true.

---

### 148

> **They ask:** Will "They have crossed the river." ever appear, and when?
>
> **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 30 seconds
> - Effect: Send Chat: Source Player Player 1, Message "Smoke over the hills!"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Send Chat: Source Player Player 1, Message "They have crossed the river."

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 149

> **They ask:** How do I put a belt of birch forest, 4 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 4:
        tile.terrain_id = TerrainId.FOREST_BIRCH
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 4 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 150

> **They ask:** Where do I write the texts with Python: the task "Find out who opened the gate.", the words after a victory and after a defeat?

**Vitruvius:** ```python
messages = scenario.message_manager
messages.instructions = "Find out who opened the gate."
messages.victory = "Now you know, and wish you did not."
messages.loss = "The traitor got away."
messages.hints = "Look at the map before you march."
```

These are the fields of the Messages tab. The objectives that are ticked off during the game are something else: they come from triggers with "Display as objective". With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 151

> **They ask:** You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 1, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Change Variable: Quantity 4, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
>
> What is POWER after 25 seconds?

**Vitruvius:** 10. The effects of a trigger run one after the other, from the top: 1, then 5, then 10. In the other order it would be 6.

---

### 152

> **They ask:** Scatter 40 single trees over my 80 x 80 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 80
dice = random.Random(6)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 78) for y in range(2, 78)
        if (x, y) not in taken and max(abs(x - 40), abs(y - 40)) > 12]
for x, y in dice.sample(free, 40):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_OAK.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 40 different ones, so no two trees can share a tile. The number in `random.Random(6)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 153

> **They ask:** Soldiers of player 1 at the spring should be healed by 10 hit points every 10 seconds. I work with AoE2ScenarioParser.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

heal = tm.add_trigger("Healing spring", looping=True)
heal.new_condition.timer(timer=10)
heal.new_effect.heal_object(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=10, area_x1=47, area_y1=47, area_x2=53, area_y2=53)
```

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 154

> **They ask:** You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 6, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Change Variable: Quantity 10, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
>
> What is POWER after 25 seconds?

**Vitruvius:** 32. The effects of a trigger run one after the other, from the top: 6, then 16, then 32. In the other order it would be 22.

---

### 155

> **They ask:** When my scout stands on the old stone, a hidden door should open in the wall of player 2.

**Vitruvius:** The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.

**1. "Secret door"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Object Scout Cavalry, Source Player Player 1, Area from 14, 14 to 16, 16
- Effect: Remove Object: Object Stone Wall, Source Player Player 2, Area from 39, 40 to 41, 40
- Effect: Change View: Quantity 2, Source Player Player 1, Location 40, 40
- Effect: Send Chat: Source Player Player 1, Message "Stone grinds on stone."

The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.

---

### 156

> **They ask:** What is POWER after 65 seconds?
>
> You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 6, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
> - Effect: Change Variable: Quantity 3, Operation Add, Variable POWER

**Vitruvius:** 15. The effects of a trigger run one after the other, from the top: 6, then 12, then 15. In the other order it would be 18.

---

### 157

> **They ask:** After 180 seconds my ally, player 3 (your brother), should betray me and go over to player 2.

**Vitruvius:** Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.

**1. "Betrayal"** (Enabled on, Looping off)
- Condition: Timer: Timer 180 seconds
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 1, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 3, Target Player Player 1
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 3, Target Player Player 2
- Effect: Attack Move: Source Player Player 3, Location 40, 40, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "Gold weighs more than oaths."

A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.

---

### 158

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=0)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=30)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=2)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> ```
>
> What is POWER after 35 seconds?

**Vitruvius:** 4. The effects of a trigger run one after the other, from the top: 0, then 2, then 4. In the other order it would be 2.

---

### 159

> **They ask:** Three objectives one after the other: first the quarry, then the watchtower, then the ford. The next one should appear only when the one before is done.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

**1. "Go to the quarry"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the quarry."
- Short Description: "Go to the quarry."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 65 to 15, 71
- Effect: Activate Trigger: Trigger "Go to the watchtower"

**2. "Go to the watchtower"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the watchtower."
- Short Description: "Go to the watchtower."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 65 to 71, 71
- Effect: Activate Trigger: Trigger "Go to the ford"

**3. "Go to the ford"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the ford."
- Short Description: "Go to the ford."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 9 to 15, 15
- Effect: Declare Victory: Source Player Player 1, Enabled on

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 160

> **They ask:** A square palisade around 40, 40, 10 tiles from the middle to each side, for player 2, with an opening of 5 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 40, 40, 10, 2
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.PALISADE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 161

> **They ask:** 8 players, and whoever first reaches the temple wins. Do I need 8 triggers?

**Vitruvius:** Yes, one for each player, but you need not write them 8 times: a loop does it.

**1. "Player 1 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Player 2 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 2, Enabled on

**3. "Player 3 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 3, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 3, Enabled on

**4. "Player 4 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 4, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 4, Enabled on

**5. "Player 5 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 5, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 5, Enabled on

**6. "Player 6 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 6, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 6, Enabled on

**7. "Player 7 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 7, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 7, Enabled on

**8. "Player 8 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 8, Area from 38, 68 to 42, 72
- Effect: Declare Victory: Source Player Player 8, Enabled on

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 162

> **They ask:** Scenario: player 1 Celts, player 2 Franks, both start in the Imperial Age with 800 food, 100 wood, 100 gold and 2000 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.CELTS), (PlayerId.TWO, Civilization.FRANKS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.IMPERIAL_AGE
    player.food, player.wood, player.gold, player.stone = 800, 100, 100, 2000
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 163

> **They ask:** Every 60 seconds the player must pay 50 gold to player 2. If he cannot, there is war. I work with AoE2ScenarioParser.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, DiplomacyState

due = tm.add_trigger("Tax day", looping=True)
war = tm.add_trigger("He cannot pay", enabled=False)
pay = tm.add_trigger("He pays", enabled=False)

due.new_condition.timer(timer=60)
due.new_effect.activate_trigger(trigger_id=war.trigger_id)
due.new_effect.activate_trigger(trigger_id=pay.trigger_id)

war.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=50, inverted=True)
war.new_effect.deactivate_trigger(trigger_id=pay.trigger_id)
war.new_effect.deactivate_trigger(trigger_id=due.trigger_id)
for a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    war.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)

pay.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=50)
pay.new_effect.deactivate_trigger(trigger_id=war.trigger_id)
pay.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.GOLD_STORAGE, quantity=50)
```

Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.

---

### 164

> **They ask:** My boss should call 6 woad raiders when he falls below 120 hit points, and 6 more below 40.

**Vitruvius:** Two triggers that watch his hit points. They do not loop, so each help comes once.

**1. "Below 120"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 120, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "You are stronger than you look."
- Effect, 6 times: Create Object: Object Woad Raider, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36; 51, 36; 52, 36; 53, 36

**2. "Below 40"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 40, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "To me, my guards! All of you!"
- Effect, 6 times: Create Object: Object Woad Raider, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36; 51, 36; 52, 36; 53, 36

He needs more than 120 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

### 165

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=75)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=120)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=30)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> When does the message "The gate opens." appear?

**Vitruvius:** After 225 seconds, that is 3 minutes and 45 seconds.

Each timer begins when its trigger is switched on. "First" is done after 75 seconds and wakes "Second", which waits 120 more; then "Third" waits 30: 75 + 120 + 30 = 225.

---

### 166

> **They ask:** After 600 seconds my ally, player 3 (your brother), should betray me and go over to player 2. In Python, please.

**Vitruvius:** Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState, ObjectType

betray = tm.add_trigger("Betrayal")
betray.new_condition.timer(timer=600)
for a, b in ((PlayerId.ONE, PlayerId.THREE), (PlayerId.THREE, PlayerId.ONE)):
    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)
for a, b in ((PlayerId.TWO, PlayerId.THREE), (PlayerId.THREE, PlayerId.TWO)):
    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ALLY)
betray.new_effect.attack_move(source_player=PlayerId.THREE, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
betray.new_effect.send_chat(source_player=PlayerId.ONE, message="Gold weighs more than oaths.")
```

A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.

---

### 167

> **They ask:** How many spearmen appear in all?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=95)
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=30)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```

**Vitruvius:** 3.

"Wave" runs every 30 seconds until "Halt" switches it off after 95. That leaves room for 3: the last one comes at 90 seconds.

---

### 168

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.or_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> A monk and a knight stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: the monk in any case, and (archer or knight). The `Or` joins only its two neighbours. What stands without a joint must always be true.

---

### 169

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=30)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> early.new_effect.activate_trigger(trigger_id=early.trigger_id)
>
> late.new_condition.timer(timer=5)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> ```
>
> Will "Smoke over the hills!" ever appear, and when?

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 170

> **They ask:** Python script for a winding river through the middle of my scenario map (168 tiles), with 1 ford please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 168
fords = [84]
for tile in mm.terrain:
    middle = 84 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 3:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 4.5:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the ford. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 171

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.or_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.and_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> A king stands in the area, nobody else. Does the gate open?

**Vitruvius:** No. The trigger asks for: archer, or (knight and king) together. `And` binds more tightly than `Or`.

---

### 172

> **They ask:** Draw a paved road from 10, 10 to 70, 65 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 10), (70, 65)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 173

> **They ask:** Whoever holds the old mill should get 30 food every 20 seconds. If both players have soldiers there, nobody gets anything. In Python, please.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, ObjectType, Operation

place = dict(area_x1=36, area_y1=16, area_x2=44, area_y2=24)
for player, other in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    pay = tm.add_trigger(f"Income {player.name}", looping=True)
    pay.new_condition.timer(timer=20)
    pay.new_condition.objects_in_area(source_player=player, object_type=ObjectType.MILITARY, quantity=1, **place)
    pay.new_condition.objects_in_area(source_player=other, object_type=ObjectType.MILITARY, quantity=1, inverted=True, **place)
    pay.new_effect.modify_resource(source_player=player, tribute_list=Attribute.FOOD_STORAGE, operation=Operation.ADD, quantity=30)
```

The timer does not begin anew when the place is taken. Whoever arrives after the 20 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 174

> **They ask:** My hero (a scout cavalry) should have 2 lives. When he dies he comes back at the camp, and after the last one it is over.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

You need the variable LIVES.

**1. "Begin"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 2, Operation Set, Variable LIVES

**2. "He returns"** (Enabled on, Looping **on**, Display on Screen on)
- Short Description: "Lives: <LIVES>"
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Larger
- Effect: Change Variable: Quantity 1, Operation Subtract, Variable LIVES
- Effect: Create Object: Object Scout Cavalry, Source Player Player 1, Location 10, 10

**3. "Over"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

He must be the only scout cavalry of the player, or his death goes unnoticed.

---

### 175

> **They ask:** A square palisade around 30, 50, 12 tiles from the middle to each side, for player 2, with an opening of 3 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 30, 50, 12, 1
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.PALISADE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 176

> **They ask:** Every 180 seconds the player must pay 100 gold to player 2. If he cannot, there is war.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

**1. "Tax day"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 180 seconds
- Effect: Activate Trigger: Trigger "He cannot pay"
- Effect: Activate Trigger: Trigger "He pays"

**2. "He cannot pay"** (Enabled **off**, Looping off)
- Condition: Accumulate Attribute: Quantity 100, Resource Gold, Source Player Player 1, Inverted on
- Effect: Deactivate Trigger: Trigger "He pays"
- Effect: Deactivate Trigger: Trigger "Tax day"
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 1, Target Player Player 2
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 2, Target Player Player 1

**3. "He pays"** (Enabled **off**, Looping off)
- Condition: Accumulate Attribute: Quantity 100, Resource Gold, Source Player Player 1
- Effect: Deactivate Trigger: Trigger "He cannot pay"
- Effect: Tribute: Quantity 100, Resource Gold, Source Player Player 1, Target Player Player 2

Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.

---

### 177

> **They ask:** 4 round islands for a naval scenario, 144 tiles, one for each player. With Python.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 144
islands = [(36, 36), (108, 36), (36, 108), (108, 108)]
for tile in mm.terrain:
    far = min(math.hypot(tile.x - x, tile.y - y) for x, y in islands)
    if far <= 18:
        tile.terrain_id = TerrainId.GRASS_1
    elif far <= 20:
        tile.terrain_id = TerrainId.BEACH
    elif far <= 26:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    else:
        tile.terrain_id = TerrainId.WATER_DEEP
```

Each tile asks for the nearest island: land, then beach, then shallow water, then deep. No island touches another, so the players need ships. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 178

> **They ask:** My scenario should begin with the camera at 53, 25 and a population limit of 200 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 53, 25
player.population_cap = 200
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 179

> **They ask:** 3 players, and whoever first reaches the temple wins. Do I need 3 triggers?

**Vitruvius:** Yes, one for each player, but you need not write them three times: a loop does it.

**1. "Player 1 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 38, 38 to 42, 42
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Player 2 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 38, 38 to 42, 42
- Effect: Declare Victory: Source Player Player 2, Enabled on

**3. "Player 3 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 3, Area from 38, 38 to 42, 42
- Effect: Declare Victory: Source Player Player 3, Enabled on

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 180

> **They ask:** Three objectives one after the other: first the watchtower, then the shrine, then the quarry. The next one should appear only when the one before is done. In Python, please.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

places = [
    ("the watchtower", 68, 68),
    ("the shrine", 40, 70),
    ("the quarry", 68, 12),
]
before = None
for name, x, y in places:
    quest = tm.add_trigger(f"Go to {name}", description=f"Go to {name}.", short_description=f"Go to {name}.", enabled=before is None,
                           display_as_objective=True, display_on_screen=True)
    quest.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=x - 3, area_y1=y - 3, area_x2=x + 3, area_y2=y + 3)
    if before:
        before.new_effect.activate_trigger(trigger_id=quest.trigger_id)
    before = quest
before.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 181

> **They ask:** My scenario should begin with the camera at 15, 56 and a population limit of 75 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 15, 56
player.population_cap = 75
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 182

> **They ask:** Soldiers of player 1 at the spring should be healed by 5 hit points every 2 seconds. I work with AoE2ScenarioParser.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

heal = tm.add_trigger("Healing spring", looping=True)
heal.new_condition.timer(timer=2)
heal.new_effect.heal_object(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=37, area_y1=17, area_x2=43, area_y2=23)
```

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 183

> **They ask:** Scenario: player 1 Romans, player 2 Huns, both start in the Castle Age with 200 food, 1000 wood, 2000 gold and 200 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.ROMANS), (PlayerId.TWO, Civilization.HUNS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.CASTLE_AGE
    player.food, player.wood, player.gold, player.stone = 200, 1000, 2000, 200
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 184

> **They ask:** Three objectives one after the other: first the harbour, then the watchtower, then the shrine. The next one should appear only when the one before is done.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

**1. "Go to the harbour"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the harbour."
- Short Description: "Go to the harbour."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 9 to 71, 15
- Effect: Activate Trigger: Trigger "Go to the watchtower"

**2. "Go to the watchtower"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the watchtower."
- Short Description: "Go to the watchtower."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 65 to 71, 71
- Effect: Activate Trigger: Trigger "Go to the shrine"

**3. "Go to the shrine"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the shrine."
- Short Description: "Go to the shrine."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 9 to 15, 15
- Effect: Declare Victory: Source Player Player 1, Enabled on

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 185

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Knight, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: And
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> An archer and a monk stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: (knight and archer) together, or monk. `And` binds more tightly than `Or`.

---

### 186

> **They ask:** Python script for a winding river through the middle of my scenario map (144 tiles), with 3 fords please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 144
fords = [36, 72, 108]
for tile in mm.terrain:
    middle = 72 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 4:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 5.5:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the 3 fords. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 187

> **They ask:** I need a round lake at 45, 35, 36 tiles across, with a beach and 8 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 45, tile.y - 35)
    if far <= 18:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 19.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(8):
    angle = 2 * math.pi * i / 8
    fish_x, fish_y = 45 + 9 * math.cos(angle), 35 + 9 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 18 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 188

> **They ask:** Scatter 40 single trees over my 120 x 120 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 120
dice = random.Random(97)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 118) for y in range(2, 118)
        if (x, y) not in taken and max(abs(x - 60), abs(y - 60)) > 12]
for x, y in dice.sample(free, 40):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_A.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 40 different ones, so no two trees can share a tile. The number in `random.Random(97)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 189

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POINTS
>
> **2. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 15, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on

**Vitruvius:** After 30 seconds.

"Pay" adds 5 every 10 seconds. To reach 15 it must run 3 times, for 2 times give only 10: 3 x 10 = 30. "End" stands below "Pay" and sees the new number in the same second.

---

### 190

> **They ask:** When does the message "The gate opens." appear?
>
> **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 30 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."

**Vitruvius:** After 110 seconds, that is 1 minute and 50 seconds.

Each timer begins when its trigger is switched on. "First" is done after 60 seconds and wakes "Second", which waits 30 more; then "Third" waits 20: 60 + 30 + 20 = 110.

---

### 191

> **They ask:** Nobody stands in the area. Does the gate open?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.and_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.or_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```

**Vitruvius:** No. The trigger asks for: (king and monk) together, or archer. `And` binds more tightly than `Or`.

---

### 192

> **They ask:** You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 6, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 30 seconds
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
> - Effect: Change Variable: Quantity 4, Operation Add, Variable POWER
>
> What is POWER after 35 seconds?

**Vitruvius:** 16. The effects of a trigger run one after the other, from the top: 6, then 12, then 16. In the other order it would be 20.

---

### 193

> **They ask:** With a chance of 50 percent "Envoys arrive with gifts." should appear, otherwise "The oracle is silent.", and only one of them.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

**1. "Left"** (Enabled on, Looping off)
- Condition: Chance: Quantity 50
- Effect: Deactivate Trigger: Trigger "Right"
- Effect: Send Chat: Source Player Player 1, Message "Envoys arrive with gifts."

**2. "Right"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Deactivate Trigger: Trigger "Left"
- Effect: Send Chat: Source Player Player 1, Message "The oracle is silent."

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 194

> **They ask:** When my monk stands on the old stone, a hidden door should open in the wall of player 2.

**Vitruvius:** The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.

**1. "Secret door"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 59, 19 to 61, 21
- Effect: Remove Object: Object Stone Wall, Source Player Player 2, Area from 39, 40 to 41, 40
- Effect: Change View: Quantity 2, Source Player Player 1, Location 40, 40
- Effect: Send Chat: Source Player Player 1, Message "Stone grinds on stone."

The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.

---

### 195

> **They ask:** **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 120 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The king is awake."
>
> When does the message "The king is awake." appear?

**Vitruvius:** After 200 seconds, that is 3 minutes and 20 seconds.

Each timer begins when its trigger is switched on. "First" is done after 20 seconds and wakes "Second", which waits 120 more; then "Third" waits 60: 20 + 120 + 60 = 200.

---

### 196

> **They ask:** After 480 seconds my ally, player 3 (the duke), should betray me and go over to player 2.

**Vitruvius:** Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.

**1. "Betrayal"** (Enabled on, Looping off)
- Condition: Timer: Timer 480 seconds
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 1, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 3, Target Player Player 1
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 3, Target Player Player 2
- Effect: Attack Move: Source Player Player 3, Location 40, 40, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "Gold weighs more than oaths."

A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.

---

### 197

> **They ask:** Will "The king is awake." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=60)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down.")
> early.new_effect.activate_trigger(trigger_id=late.trigger_id)
>
> late.new_condition.timer(timer=90)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
> ```

**Vitruvius:** Yes, after 150 seconds, that is 2 minutes and 30 seconds. "Late" begins switched off; "Early" wakes it after 60 seconds, and only then do its own 90 seconds begin.

---

### 198

> **They ask:** What is POWER after 65 seconds?
>
> ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=4)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=60)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=2)
> ```

**Vitruvius:** 10. The effects of a trigger run one after the other, from the top: 4, then 8, then 10. In the other order it would be 12.

---

### 199

> **They ask:** I need a round lake at 40, 40, 36 tiles across, with a beach and 6 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 40, tile.y - 40)
    if far <= 18:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 19.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(6):
    angle = 2 * math.pi * i / 6
    fish_x, fish_y = 40 + 9 * math.cos(angle), 40 + 9 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 18 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 200

> **They ask:** Whoever holds the old sawmill should get 30 wood every 60 seconds. If both players have soldiers there, nobody gets anything. I work with AoE2ScenarioParser.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, ObjectType, Operation

place = dict(area_x1=36, area_y1=16, area_x2=44, area_y2=24)
for player, other in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    pay = tm.add_trigger(f"Income {player.name}", looping=True)
    pay.new_condition.timer(timer=60)
    pay.new_condition.objects_in_area(source_player=player, object_type=ObjectType.MILITARY, quantity=1, **place)
    pay.new_condition.objects_in_area(source_player=other, object_type=ObjectType.MILITARY, quantity=1, inverted=True, **place)
    pay.new_effect.modify_resource(source_player=player, tribute_list=Attribute.WOOD_STORAGE, operation=Operation.ADD, quantity=30)
```

The timer does not begin anew when the place is taken. Whoever arrives after the 60 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 201

> **They ask:** Scatter 60 single trees over my 80 x 80 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 80
dice = random.Random(59)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 78) for y in range(2, 78)
        if (x, y) not in taken and max(abs(x - 40), abs(y - 40)) > 12]
for x, y in dice.sample(free, 60):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_OAK.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 60 different ones, so no two trees can share a tile. The number in `random.Random(59)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 202

> **They ask:** Will "The bridge is down." ever appear, and when?
>
> **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bells ring."
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 40 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bridge is down."

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 203

> **They ask:** Player 2 must not be able to train battering rams and monks, and not build castles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[2]
player.disabled_units = [UnitInfo.BATTERING_RAM.ID, UnitInfo.MONK.ID]
player.disabled_buildings = [BuildingInfo.CASTLE.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 204

> **They ask:** **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 75 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bridge is down."
>
> When does the message "The bridge is down." appear?

**Vitruvius:** After 185 seconds, that is 3 minutes and 5 seconds.

Each timer begins when its trigger is switched on. "First" is done after 20 seconds and wakes "Second", which waits 90 more; then "Third" waits 75: 20 + 90 + 75 = 185.

---

[Next page](scenario_practice_v1_04.md)
