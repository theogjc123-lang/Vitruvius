# scenario_practice_v1, page 1 of 5

### 1

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> A knight stands in the area, nobody else. Does the gate open?

**Vitruvius:** No. The trigger asks for: king and knight. Without `Or` every condition must be true.

---

### 2

> **They ask:** You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 30, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Variable: Quantity 2, Operation Add, Variable POINTS
>
> When does the game end?

**Vitruvius:** After 151 seconds, that is 2 minutes and 31 seconds.

"Pay" adds 2 every 10 seconds. To reach 30 it must run 15 times, for 14 times give only 28: 15 x 10 = 150. "End" stands **above** "Pay", so in second 150 it has already looked, and sees the new number one second later.

---

### 3

> **They ask:** How do I raise a hill of height 5 at 40, 40 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(5, 34, 34, 46, 46)
```

The square you name becomes the flat top, 13 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 4

> **They ask:** Three objectives one after the other: first the quarry, then the ford, then the mill. The next one should appear only when the one before is done.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

**1. "Go to the quarry"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the quarry."
- Short Description: "Go to the quarry."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 37, 67 to 43, 73
- Effect: Activate Trigger: Trigger "Go to the ford"

**2. "Go to the ford"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the ford."
- Short Description: "Go to the ford."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 9 to 71, 15
- Effect: Activate Trigger: Trigger "Go to the mill"

**3. "Go to the mill"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the mill."
- Short Description: "Go to the mill."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 9 to 15, 15
- Effect: Declare Victory: Source Player Player 1, Enabled on

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 5

> **They ask:** Three objectives one after the other: first the shrine, then the mill, then the watchtower. The next one should appear only when the one before is done. I work with AoE2ScenarioParser.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

places = [
    ("the shrine", 12, 68),
    ("the mill", 40, 70),
    ("the watchtower", 68, 12),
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

### 6

> **They ask:** How many spearmen appear in all?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=10)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=40)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```

**Vitruvius:** 4.

"Wave" runs every 10 seconds until "Halt" switches it off after 40. In second 40 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 7

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 30, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 15 seconds
> - Effect: Change Variable: Quantity 3, Operation Add, Variable POINTS

**Vitruvius:** After 151 seconds, that is 2 minutes and 31 seconds.

"Pay" adds 3 every 15 seconds. To reach 30 it must run 10 times, for 9 times give only 27: 10 x 15 = 150. "End" stands **above** "Pay", so in second 150 it has already looked, and sees the new number one second later.

---

### 8

> **They ask:** A square palisade around 40, 40, 12 tiles from the middle to each side, for player 2, with an opening of 5 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 40, 40, 12, 2
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.PALISADE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 9

> **They ask:** Player 2 must not be able to train knights and mangonels, and not build stone walls.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[2]
player.disabled_units = [UnitInfo.KNIGHT.ID, UnitInfo.MANGONEL.ID]
player.disabled_buildings = [BuildingInfo.STONE_WALL.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 10

> **They ask:** Whoever holds the old gold mine should get 50 gold every 60 seconds. If both players have soldiers there, nobody gets anything. I work with AoE2ScenarioParser.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, ObjectType, Operation

place = dict(area_x1=16, area_y1=16, area_x2=24, area_y2=24)
for player, other in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    pay = tm.add_trigger(f"Income {player.name}", looping=True)
    pay.new_condition.timer(timer=60)
    pay.new_condition.objects_in_area(source_player=player, object_type=ObjectType.MILITARY, quantity=1, **place)
    pay.new_condition.objects_in_area(source_player=other, object_type=ObjectType.MILITARY, quantity=1, inverted=True, **place)
    pay.new_effect.modify_resource(source_player=player, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=50)
```

The timer does not begin anew when the place is taken. Whoever arrives after the 60 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 11

> **They ask:** How do I raise a hill of height 4 at 40, 40 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(4, 34, 34, 46, 46)
```

The square you name becomes the flat top, 13 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 12

> **They ask:** Player 1 must not be able to train knights and mangonels, and not build stone walls.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[1]
player.disabled_units = [UnitInfo.KNIGHT.ID, UnitInfo.MANGONEL.ID]
player.disabled_buildings = [BuildingInfo.STONE_WALL.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 13

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=4)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=20)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=4)
> ```
>
> What is POWER after 25 seconds?

**Vitruvius:** 12. The effects of a trigger run one after the other, from the top: 4, then 8, then 12. In the other order it would be 16.

---

### 14

> **They ask:** Will "The gate opens." ever appear, and when?
>
> **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "A rider comes from the north."
> - Effect: Activate Trigger: Trigger "Late"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."

**Vitruvius:** Yes, after 110 seconds, that is 1 minute and 50 seconds. "Late" begins switched off; "Early" wakes it after 20 seconds, and only then do its own 90 seconds begin.

---

### 15

> **They ask:** Will "The bridge is down." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=30)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> early.new_effect.activate_trigger(trigger_id=late.trigger_id)
>
> late.new_condition.timer(timer=15)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down.")
> ```

**Vitruvius:** Yes, after 45 seconds. "Late" begins switched off; "Early" wakes it after 30 seconds, and only then do its own 15 seconds begin.

---

### 16

> **They ask:** Whoever holds the old gold mine should get 50 gold every 10 seconds. If both players have soldiers there, nobody gets anything.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

**1. "Income ONE"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 36, 16 to 44, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 36, 16 to 44, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 50, Resource Gold, Source Player Player 1, Operation Add

**2. "Income TWO"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 36, 16 to 44, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 36, 16 to 44, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 50, Resource Gold, Source Player Player 2, Operation Add

The timer does not begin anew when the place is taken. Whoever arrives after the 10 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 17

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
> pay.new_condition.timer(timer=15)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=5)
> ```
>
> When does the game end?

**Vitruvius:** After 31 seconds.

"Pay" adds 5 every 15 seconds. To reach 10 it must run 2 times, for 1 times give only 5: 2 x 15 = 30. "End" stands **above** "Pay", so in second 30 it has already looked, and sees the new number one second later.

---

### 18

> **They ask:** 2 round islands for a naval scenario, 144 tiles, one for each player. With Python.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 144
islands = [(36, 36), (108, 108)]
for tile in mm.terrain:
    far = min(math.hypot(tile.x - x, tile.y - y) for x, y in islands)
    if far <= 16:
        tile.terrain_id = TerrainId.GRASS_1
    elif far <= 18:
        tile.terrain_id = TerrainId.BEACH
    elif far <= 24:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    else:
        tile.terrain_id = TerrainId.WATER_DEEP
```

Each tile asks for the nearest island: land, then beach, then shallow water, then deep. No island touches another, so the players need ships. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 19

> **They ask:** Every 60 seconds the player must pay 200 food to player 2. If he cannot, there is war. I work with AoE2ScenarioParser.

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

war.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=200, inverted=True)
war.new_effect.deactivate_trigger(trigger_id=pay.trigger_id)
war.new_effect.deactivate_trigger(trigger_id=due.trigger_id)
for a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    war.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)

pay.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=200)
pay.new_effect.deactivate_trigger(trigger_id=war.trigger_id)
pay.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.FOOD_STORAGE, quantity=200)
```

Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.

---

### 20

> **They ask:** Python script for a winding river through the middle of my scenario map (120 tiles), with 3 fords please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 120
fords = [30, 60, 90]
for tile in mm.terrain:
    middle = 60 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 2:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 3.5:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the 3 fords. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 21

> **They ask:** You need the variable POINTS.
>
> **1. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 5 seconds
> - Effect: Change Variable: Quantity 1, Operation Add, Variable POINTS
>
> **2. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 15, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> When does the game end?

**Vitruvius:** After 75 seconds, that is 1 minute and 15 seconds.

"Pay" adds 1 every 5 seconds. To reach 15 it must run 15 times: 15 x 5 = 75. "End" stands below "Pay" and sees the new number in the same second.

---

### 22

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 15 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 80 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 5.

"Wave" runs every 15 seconds until "Halt" switches it off after 80. That leaves room for 5: the last one comes at 75 seconds.

---

### 23

> **They ask:** How do I raise a hill of height 5 at 50, 30 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(5, 47, 27, 53, 33)
```

The square you name becomes the flat top, 7 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 24

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=5)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=2)
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=12)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```

**Vitruvius:** After 30 seconds.

"Pay" adds 2 every 5 seconds. To reach 12 it must run 6 times, for 5 times give only 10: 6 x 5 = 30. "End" stands below "Pay" and sees the new number in the same second.

---

### 25

> **They ask:** I need a round lake at 45, 35, 16 tiles across, with a beach and 8 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 45, tile.y - 35)
    if far <= 8:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 9.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(8):
    angle = 2 * math.pi * i / 8
    fish_x, fish_y = 45 + 4 * math.cos(angle), 35 + 4 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 8 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 26

> **They ask:** Three objectives one after the other: first the watchtower, then the mill, then the harbour. The next one should appear only when the one before is done.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

**1. "Go to the watchtower"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the watchtower."
- Short Description: "Go to the watchtower."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 65 to 15, 71
- Effect: Activate Trigger: Trigger "Go to the mill"

**2. "Go to the mill"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the mill."
- Short Description: "Go to the mill."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 9, 9 to 15, 15
- Effect: Activate Trigger: Trigger "Go to the harbour"

**3. "Go to the harbour"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the harbour."
- Short Description: "Go to the harbour."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 37, 67 to 43, 73
- Effect: Declare Victory: Source Player Player 1, Enabled on

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 27

> **They ask:** How many spearmen appear in all?
>
> **1. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 225 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"
>
> **2. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 45 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

**Vitruvius:** 4.

"Wave" runs every 45 seconds until "Halt" switches it off after 225. In second 225 both want to run. "Halt" stands above and is quicker, so the last one does not come. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 28

> **They ask:** Scatter 90 single trees over my 120 x 120 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 120
dice = random.Random(77)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 118) for y in range(2, 118)
        if (x, y) not in taken and max(abs(x - 60), abs(y - 60)) > 12]
for x, y in dice.sample(free, 90):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_A.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 90 different ones, so no two trees can share a tile. The number in `random.Random(77)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 29

> **They ask:** Every 120 seconds the player must pay 100 gold to player 2. If he cannot, there is war.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

**1. "Tax day"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 120 seconds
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

### 30

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=30)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=120)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=45)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="They have crossed the river.")
> ```
>
> When does the message "They have crossed the river." appear?

**Vitruvius:** After 195 seconds, that is 3 minutes and 15 seconds.

Each timer begins when its trigger is switched on. "First" is done after 30 seconds and wakes "Second", which waits 120 more; then "Third" waits 45: 30 + 120 + 45 = 195.

---

### 31

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=25)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=20)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=5)
> ```

**Vitruvius:** After 101 seconds, that is 1 minute and 41 seconds.

"Pay" adds 5 every 20 seconds. To reach 25 it must run 5 times, for 4 times give only 20: 5 x 20 = 100. "End" stands **above** "Pay", so in second 100 it has already looked, and sees the new number one second later.

---

### 32

> **They ask:** How do I put a belt of jungle forest, 6 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 6:
        tile.terrain_id = TerrainId.FOREST_JUNGLE
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 6 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 33

> **They ask:** My hero (a scout cavalry) should have 5 lives. When he dies he comes back at the camp, and after the last one it is over.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

You need the variable LIVES.

**1. "Begin"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 5, Operation Set, Variable LIVES

**2. "He returns"** (Enabled on, Looping **on**, Display on Screen on)
- Short Description: "Lives: <LIVES>"
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Larger
- Effect: Change Variable: Quantity 1, Operation Subtract, Variable LIVES
- Effect: Create Object: Object Scout Cavalry, Source Player Player 1, Location 60, 20

**3. "Over"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

He must be the only scout cavalry of the player, or his death goes unnoticed.

---

### 34

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 12, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 5 seconds
> - Effect: Change Variable: Quantity 2, Operation Add, Variable POINTS

**Vitruvius:** After 31 seconds.

"Pay" adds 2 every 5 seconds. To reach 12 it must run 6 times, for 5 times give only 10: 6 x 5 = 30. "End" stands **above** "Pay", so in second 30 it has already looked, and sees the new number one second later.

---

### 35

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=30)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=2)
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=20)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```

**Vitruvius:** After 300 seconds, that is 5 minutes.

"Pay" adds 2 every 30 seconds. To reach 20 it must run 10 times, for 9 times give only 18: 10 x 30 = 300. "End" stands below "Pay" and sees the new number in the same second.

---

### 36

> **They ask:** When does the message "Smoke over the hills!" appear?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=120)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=10)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=120)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> ```

**Vitruvius:** After 250 seconds, that is 4 minutes and 10 seconds.

Each timer begins when its trigger is switched on. "First" is done after 120 seconds and wakes "Second", which waits 10 more; then "Third" waits 120: 120 + 10 + 120 = 250.

---

### 37

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=20)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=40)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 2.

"Wave" runs every 20 seconds until "Halt" switches it off after 40. In second 40 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 38

> **They ask:** Will "The harvest is in." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=30)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> early.new_effect.activate_trigger(trigger_id=early.trigger_id)
>
> late.new_condition.timer(timer=5)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The harvest is in.")
> ```

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 39

> **They ask:** Scenario: player 1 Persians, player 2 Vikings, both start in the Dark Age with 2000 food, 100 wood, 500 gold and 500 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.PERSIANS), (PlayerId.TWO, Civilization.VIKINGS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.DARK_AGE
    player.food, player.wood, player.gold, player.stone = 2000, 100, 500, 500
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 40

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=30)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=20)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=1)
> ```
>
> When does the game end?

**Vitruvius:** After 601 seconds, that is 10 minutes and 1 second.

"Pay" adds 1 every 20 seconds. To reach 30 it must run 30 times: 30 x 20 = 600. "End" stands **above** "Pay", so in second 600 it has already looked, and sees the new number one second later.

---

### 41

> **They ask:** Three objectives one after the other: first the ford, then the mill, then the quarry. The next one should appear only when the one before is done.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

**1. "Go to the ford"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the ford."
- Short Description: "Go to the ford."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 9 to 71, 15
- Effect: Activate Trigger: Trigger "Go to the mill"

**2. "Go to the mill"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the mill."
- Short Description: "Go to the mill."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 65, 65 to 71, 71
- Effect: Activate Trigger: Trigger "Go to the quarry"

**3. "Go to the quarry"** (Enabled **off**, Looping off, Display as objective on, Display on Screen on)
- Description: "Go to the quarry."
- Short Description: "Go to the quarry."
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 37, 67 to 43, 73
- Effect: Declare Victory: Source Player Player 1, Enabled on

A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.

---

### 42

> **They ask:** When does the message "Smoke over the hills!" appear?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=15)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=20)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=10)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> ```

**Vitruvius:** After 45 seconds.

Each timer begins when its trigger is switched on. "First" is done after 15 seconds and wakes "Second", which waits 20 more; then "Third" waits 10: 15 + 20 + 10 = 45.

---

### 43

> **They ask:** How do I raise a hill of height 2 at 30, 50 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(2, 24, 44, 36, 56)
```

The square you name becomes the flat top, 13 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 44

> **They ask:** How do I raise a hill of height 2 at 40, 40 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(2, 36, 36, 44, 44)
```

The square you name becomes the flat top, 9 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 45

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=60)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> early.new_effect.activate_trigger(trigger_id=early.trigger_id)
>
> late.new_condition.timer(timer=90)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down.")
> ```
>
> Will "The bridge is down." ever appear, and when?

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 46

> **They ask:** How many spearmen appear in all?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=320)
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=45)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```

**Vitruvius:** 7.

"Wave" runs every 45 seconds until "Halt" switches it off after 320. That leaves room for 7: the last one comes at 315 seconds.

---

### 47

> **They ask:** Will "The king is awake." ever appear, and when?
>
> **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bridge is down."
> - Effect: Activate Trigger: Trigger "Early"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The king is awake."

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 48

> **They ask:** My scenario should begin with the camera at 31, 53 and a population limit of 200 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 31, 53
player.population_cap = 200
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 49

> **They ask:** Draw a old, broken road from 10, 10 to 70, 65 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 10), (70, 65)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD_BROKEN
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 50

> **They ask:** My scenario should begin with the camera at 40, 38 and a population limit of 75 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 40, 38
player.population_cap = 75
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 51

> **They ask:** Scenario: player 1 Romans, player 2 Byzantines, both start in the Imperial Age with 200 food, 100 wood, 200 gold and 2000 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.ROMANS), (PlayerId.TWO, Civilization.BYZANTINES)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.IMPERIAL_AGE
    player.food, player.wood, player.gold, player.stone = 200, 100, 200, 2000
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 52

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Objects In Area: Quantity 1, Object Knight, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> Nobody stands in the area. Does the gate open?

**Vitruvius:** No. The trigger asks for: monk and knight. Without `Or` every condition must be true.

---

### 53

> **They ask:** Player 1 must not be able to train archers and mangonels, and not build castles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[1]
player.disabled_units = [UnitInfo.ARCHER.ID, UnitInfo.MANGONEL.ID]
player.disabled_buildings = [BuildingInfo.CASTLE.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 54

> **They ask:** Draw a dirt road from 10, 10 to 70, 65 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 10), (70, 65)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.DIRT_1
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 55

> **They ask:** How do I raise a hill of height 4 at 50, 30 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(4, 47, 27, 53, 33)
```

The square you name becomes the flat top, 7 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 56

> **They ask:** What is POWER after 25 seconds?
>
> You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 0, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER

**Vitruvius:** 10. The effects of a trigger run one after the other, from the top: 0, then 5, then 10. In the other order it would be 5.

---

### 57

> **They ask:** When does the message "The king is awake." appear?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=30)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=45)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=75)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
> ```

**Vitruvius:** After 150 seconds, that is 2 minutes and 30 seconds.

Each timer begins when its trigger is switched on. "First" is done after 30 seconds and wakes "Second", which waits 45 more; then "Third" waits 75: 30 + 45 + 75 = 150.

---

### 58

> **They ask:** What is POWER after 65 seconds?
>
> You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 1, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER

**Vitruvius:** 12. The effects of a trigger run one after the other, from the top: 1, then 6, then 12. In the other order it would be 7.

---

### 59

> **They ask:** 4 players, and whoever first reaches the temple wins. Do I need 4 triggers?

**Vitruvius:** Yes, one for each player, but you need not write them 4 times: a loop does it.

**1. "Player 1 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 69, 39 to 71, 41
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Player 2 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 69, 39 to 71, 41
- Effect: Declare Victory: Source Player Player 2, Enabled on

**3. "Player 3 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 3, Area from 69, 39 to 71, 41
- Effect: Declare Victory: Source Player Player 3, Enabled on

**4. "Player 4 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 4, Area from 69, 39 to 71, 41
- Effect: Declare Victory: Source Player Player 4, Enabled on

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 60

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
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=10)
> ```

**Vitruvius:** 18. The effects of a trigger run one after the other, from the top: 4, then 8, then 18. In the other order it would be 28.

---

### 61

> **They ask:** My scenario should begin with the camera at 21, 55 and a population limit of 200 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 21, 55
player.population_cap = 200
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 62

> **They ask:** My boss should call 3 spearmen when he falls below 100 hit points, and 3 more below 50.

**Vitruvius:** Two triggers that watch his hit points. They do not loop, so each help comes once.

**1. "Below 100"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 100, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "You are stronger than you look."
- Effect, 3 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36

**2. "Below 50"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 50, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "To me, my guards! All of you!"
- Effect, 3 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36

He needs more than 100 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

### 63

> **They ask:** How do I put a belt of oak forest, 4 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 4:
        tile.terrain_id = TerrainId.FOREST_OAK
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 4 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 64

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: And
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> A monk and an archer and a king stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: monk, or (archer and king) together. `And` binds more tightly than `Or`.

---

### 65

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
> second.new_condition.timer(timer=10)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=75)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
> ```
>
> When does the message "The king is awake." appear?

**Vitruvius:** After 160 seconds, that is 2 minutes and 40 seconds.

Each timer begins when its trigger is switched on. "First" is done after 75 seconds and wakes "Second", which waits 10 more; then "Third" waits 75: 75 + 10 + 75 = 160.

---

### 66

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> A king and an archer stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: king or archer. The `Or` joins the two: one is enough.

---

### 67

> **They ask:** My hero (a knight) should have 3 lives. When he dies he comes back at the camp, and after the last one it is over. In Python, please.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

lives = tm.add_variable("LIVES").variable_id

begin = tm.add_trigger("Begin")
begin.new_effect.change_variable(variable=lives, operation=Operation.SET, quantity=3)

again = tm.add_trigger("He returns", looping=True, short_description="Lives: <LIVES>", display_on_screen=True)
again.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=0)
again.new_condition.variable_value(variable=lives, comparison=Comparison.LARGER, quantity=1)
again.new_effect.change_variable(variable=lives, operation=Operation.SUBTRACT, quantity=1)
again.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.ONE, location_x=20, location_y=60)

over = tm.add_trigger("Over")
over.new_condition.variable_value(variable=lives, comparison=Comparison.EQUAL, quantity=1)
over.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=0)
over.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

He must be the only knight of the player, or his death goes unnoticed.

---

### 68

> **They ask:** Soldiers of player 1 at the spring should be healed by 5 hit points every 5 seconds.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

**1. "Healing spring"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 5 seconds
- Effect: Heal Object: Quantity 5, Source Player Player 1, Area from 27, 27 to 33, 33, Object Type Military

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 69

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 25, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POINTS

**Vitruvius:** After 51 seconds.

"Pay" adds 5 every 10 seconds. To reach 25 it must run 5 times, for 4 times give only 20: 5 x 10 = 50. "End" stands **above** "Pay", so in second 50 it has already looked, and sees the new number one second later.

---

### 70

> **They ask:** How do I put a belt of birch forest, 6 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 6:
        tile.terrain_id = TerrainId.FOREST_BIRCH
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 6 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 71

> **They ask:** Scatter 90 single trees over my 80 x 80 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 80
dice = random.Random(3)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 78) for y in range(2, 78)
        if (x, y) not in taken and max(abs(x - 40), abs(y - 40)) > 12]
for x, y in dice.sample(free, 90):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_OAK.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 90 different ones, so no two trees can share a tile. The number in `random.Random(3)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

[Next page](scenario_practice_v1_02.md)
