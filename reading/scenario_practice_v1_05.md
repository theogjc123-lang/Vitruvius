# scenario_practice_v1, page 5 of 5

### 274

> **They ask:** With a chance of 50 percent "The oracle is silent." should appear, otherwise "Envoys arrive with gifts.", and only one of them. In Python, please.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

left = tm.add_trigger("Left")
right = tm.add_trigger("Right")

left.new_condition.chance(quantity=50)
left.new_effect.deactivate_trigger(trigger_id=right.trigger_id)
left.new_effect.send_chat(source_player=PlayerId.ONE, message="The oracle is silent.")

right.new_effect.deactivate_trigger(trigger_id=left.trigger_id)
right.new_effect.send_chat(source_player=PlayerId.ONE, message="Envoys arrive with gifts.")
```

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 275

> **They ask:** A square stone wall around 30, 50, 12 tiles from the middle to each side, for player 2, with an opening of 3 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 30, 50, 12, 1
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.STONE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 276

> **They ask:** Whoever holds the old mill should get 20 food every 10 seconds. If both players have soldiers there, nobody gets anything.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

**1. "Income ONE"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 56, 56 to 64, 64, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 56, 56 to 64, 64, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 20, Resource Food, Source Player Player 1, Operation Add

**2. "Income TWO"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 56, 56 to 64, 64, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 56, 56 to 64, 64, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 20, Resource Food, Source Player Player 2, Operation Add

The timer does not begin anew when the place is taken. Whoever arrives after the 10 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 277

> **They ask:** When does the message "The harvest is in." appear?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=20)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=10)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=90)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="The harvest is in.")
> ```

**Vitruvius:** After 120 seconds, that is 2 minutes.

Each timer begins when its trigger is switched on. "First" is done after 20 seconds and wakes "Second", which waits 10 more; then "Third" waits 90: 20 + 10 + 90 = 120.

---

### 278

> **They ask:** With a chance of 25 percent "The oracle is silent." should appear, otherwise "Envoys arrive with gifts.", and only one of them. I work with AoE2ScenarioParser.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

left = tm.add_trigger("Left")
right = tm.add_trigger("Right")

left.new_condition.chance(quantity=25)
left.new_effect.deactivate_trigger(trigger_id=right.trigger_id)
left.new_effect.send_chat(source_player=PlayerId.ONE, message="The oracle is silent.")

right.new_effect.deactivate_trigger(trigger_id=left.trigger_id)
right.new_effect.send_chat(source_player=PlayerId.ONE, message="Envoys arrive with gifts.")
```

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 279

> **They ask:** Three objectives one after the other: first the watchtower, then the mill, then the shrine. The next one should appear only when the one before is done. In Python, please.

**Vitruvius:** Only the first is switched on. Each one wakes the next, and the last ends the game.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

places = [
    ("the watchtower", 12, 68),
    ("the mill", 68, 68),
    ("the shrine", 12, 12),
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

### 280

> **They ask:** Will "Smoke over the hills!" ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=10)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
> early.new_effect.activate_trigger(trigger_id=early.trigger_id)
>
> late.new_condition.timer(timer=90)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> ```

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 281

> **They ask:** What is POWER after 25 seconds?
>
> ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=6)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=20)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=3)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> ```

**Vitruvius:** 18. The effects of a trigger run one after the other, from the top: 6, then 9, then 18. In the other order it would be 15.

---

### 282

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 30 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 3.

"Wave" runs every 30 seconds until "Halt" switches it off after 90. In second 90 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 283

> **They ask:** 3 round islands for a naval scenario, 144 tiles, one for each player. With Python.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 144
islands = [(36, 36), (108, 36), (72, 108)]
for tile in mm.terrain:
    far = min(math.hypot(tile.x - x, tile.y - y) for x, y in islands)
    if far <= 20:
        tile.terrain_id = TerrainId.GRASS_1
    elif far <= 22:
        tile.terrain_id = TerrainId.BEACH
    elif far <= 28:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    else:
        tile.terrain_id = TerrainId.WATER_DEEP
```

Each tile asks for the nearest island: land, then beach, then shallow water, then deep. No island touches another, so the players need ships. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 284

> **They ask:** Soldiers of player 1 at the spring should be healed by 2 hit points every 5 seconds.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

**1. "Healing spring"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 5 seconds
- Effect: Heal Object: Quantity 2, Source Player Player 1, Area from 27, 27 to 33, 33, Object Type Military

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 285

> **They ask:** My boss should call 4 pikemen when he falls below 150 hit points, and 4 more below 75.

**Vitruvius:** Two triggers that watch his hit points. They do not loop, so each help comes once.

**1. "Below 150"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 150, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "You are stronger than you look."
- Effect, 4 times: Create Object: Object Pikeman, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36; 51, 36

**2. "Below 75"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 75, Unit your Knight, Comparison Less
- Effect: Send Chat: Source Player Player 1, Message "To me, my guards! All of you!"
- Effect, 4 times: Create Object: Object Pikeman, Source Player Player 2, each on its own tile: 48, 36; 49, 36; 50, 36; 51, 36

He needs more than 150 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

### 286

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=10)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=60)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=60)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
> ```
>
> When does the message "The king is awake." appear?

**Vitruvius:** After 130 seconds, that is 2 minutes and 10 seconds.

Each timer begins when its trigger is switched on. "First" is done after 10 seconds and wakes "Second", which waits 60 more; then "Third" waits 60: 10 + 60 + 60 = 130.

---

### 287

> **They ask:** My hero (a knight) should have 2 lives. When he dies he comes back at the camp, and after the last one it is over.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

You need the variable LIVES.

**1. "Begin"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 2, Operation Set, Variable LIVES

**2. "He returns"** (Enabled on, Looping **on**, Display on Screen on)
- Short Description: "Lives: <LIVES>"
- Condition: Own Fewer Objects: Quantity 0, Object Knight, Source Player Player 1
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Larger
- Effect: Change Variable: Quantity 1, Operation Subtract, Variable LIVES
- Effect: Create Object: Object Knight, Source Player Player 1, Location 60, 20

**3. "Over"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Object Knight, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

He must be the only knight of the player, or his death goes unnoticed.

---

### 288

> **They ask:** 4 players, and whoever first reaches the temple wins. Do I need 4 triggers? In Python, please.

**Vitruvius:** Yes, one for each player, but you need not write them 4 times: a loop does it.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

for player in PlayerId.all(exclude_gaia=True)[:4]:
    win = tm.add_trigger(f"Player {player} arrives")
    win.new_condition.objects_in_area(source_player=player, quantity=1, area_x1=67, area_y1=37, area_x2=73, area_y2=43)
    win.new_effect.declare_victory(source_player=player, enabled=True)
```

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 289

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> A monk and an archer stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: monk or archer. The `Or` joins the two: one is enough.

---

### 290

> **They ask:** How do I set up 4 against 4 in a scenario with Python? Players 1 to 4 are allies, and so are 5 to 8.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState

pm = scenario.player_manager
pm.active_players = 8
teams = [[1, 2, 3, 4], [5, 6, 7, 8]]
for team in teams:
    for player in team:
        for other in range(1, 9):
            if other != player:
                stance = DiplomacyState.ALLY if other in team else DiplomacyState.ENEMY
                pm.players[player].set_player_diplomacy(other, stance)
```

Each player has his own list of stances, so every friendship must be written down twice, once on each side. The loop takes care of that. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 291

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Knight, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> A knight and a king stand in the area, nobody else. Does the gate open?

**Vitruvius:** Yes. The trigger asks for: knight or king. The `Or` joins the two: one is enough.

---

### 292

> **They ask:** A square stone wall around 50, 30, 8 tiles from the middle to each side, for player 2, with an opening of 3 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 50, 30, 8, 1
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.STONE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 293

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> Nobody stands in the area. Does the gate open?

**Vitruvius:** No. The trigger asks for: king and monk. Without `Or` every condition must be true.

---

### 294

> **They ask:** With a chance of 75 percent "The oracle is silent." should appear, otherwise "A storm sinks the grain ships.", and only one of them. I work with AoE2ScenarioParser.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

left = tm.add_trigger("Left")
right = tm.add_trigger("Right")

left.new_condition.chance(quantity=75)
left.new_effect.deactivate_trigger(trigger_id=right.trigger_id)
left.new_effect.send_chat(source_player=PlayerId.ONE, message="The oracle is silent.")

right.new_effect.deactivate_trigger(trigger_id=left.trigger_id)
right.new_effect.send_chat(source_player=PlayerId.ONE, message="A storm sinks the grain ships.")
```

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 295

> **They ask:** My hero (a scout cavalry) should have 3 lives. When he dies he comes back at the camp, and after the last one it is over.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

You need the variable LIVES.

**1. "Begin"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 3, Operation Set, Variable LIVES

**2. "He returns"** (Enabled on, Looping **on**, Display on Screen on)
- Short Description: "Lives: <LIVES>"
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Larger
- Effect: Change Variable: Quantity 1, Operation Subtract, Variable LIVES
- Effect: Create Object: Object Scout Cavalry, Source Player Player 1, Location 20, 60

**3. "Over"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Object Scout Cavalry, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

He must be the only scout cavalry of the player, or his death goes unnoticed.

---

### 296

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=315)
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=45)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 6.

"Wave" runs every 45 seconds until "Halt" switches it off after 315. In second 315 both want to run. "Halt" stands above and is quicker, so the last one does not come. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 297

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 15 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 63 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 4.

"Wave" runs every 15 seconds until "Halt" switches it off after 63. That leaves room for 4: the last one comes at 60 seconds.

---

### 298

> **They ask:** Player 2 must not be able to train mangonels and archers, and not build stone walls.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[2]
player.disabled_units = [UnitInfo.MANGONEL.ID, UnitInfo.ARCHER.ID]
player.disabled_buildings = [BuildingInfo.STONE_WALL.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 299

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```
>
> A king stands in the area, nobody else. Does the gate open?

**Vitruvius:** No. The trigger asks for: knight and king. Without `Or` every condition must be true.

---

### 300

> **They ask:** **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The king is awake."
>
> When does the message "The king is awake." appear?

**Vitruvius:** After 110 seconds, that is 1 minute and 50 seconds.

Each timer begins when its trigger is switched on. "First" is done after 10 seconds and wakes "Second", which waits 10 more; then "Third" waits 90: 10 + 10 + 90 = 110.

---

### 301

> **They ask:** When does the message "The harvest is in." appear?
>
> **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 120 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The harvest is in."

**Vitruvius:** After 150 seconds, that is 2 minutes and 30 seconds.

Each timer begins when its trigger is switched on. "First" is done after 20 seconds and wakes "Second", which waits 120 more; then "Third" waits 10: 20 + 120 + 10 = 150.

---

### 302

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=20)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=3)
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=20)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```

**Vitruvius:** After 140 seconds, that is 2 minutes and 20 seconds.

"Pay" adds 3 every 20 seconds. To reach 20 it must run 7 times, for 6 times give only 18: 7 x 20 = 140. "End" stands below "Pay" and sees the new number in the same second.

---

### 303

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 30 seconds
> - Effect: Change Variable: Quantity 2, Operation Add, Variable POINTS
>
> **2. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 10, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on

**Vitruvius:** After 150 seconds, that is 2 minutes and 30 seconds.

"Pay" adds 2 every 30 seconds. To reach 10 it must run 5 times, for 4 times give only 8: 5 x 30 = 150. "End" stands below "Pay" and sees the new number in the same second.

---

### 304

> **They ask:** Python script for a winding river through the middle of my scenario map (168 tiles), with 3 fords please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 168
fords = [42, 84, 126]
for tile in mm.terrain:
    middle = 84 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 3:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 4.5:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the 3 fords. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 305

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=30)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=3)
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=20)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```
>
> When does the game end?

**Vitruvius:** After 210 seconds, that is 3 minutes and 30 seconds.

"Pay" adds 3 every 30 seconds. To reach 20 it must run 7 times, for 6 times give only 18: 7 x 30 = 210. "End" stands below "Pay" and sees the new number in the same second.

---

### 306

> **They ask:** **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Send Chat: Source Player Player 1, Message "They have crossed the river."
> - Effect: Activate Trigger: Trigger "Late"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 40 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bridge is down."
>
> Will "The bridge is down." ever appear, and when?

**Vitruvius:** Yes, after 50 seconds. "Late" begins switched off; "Early" wakes it after 10 seconds, and only then do its own 40 seconds begin.

---

### 307

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=105)
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=15)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 6.

"Wave" runs every 15 seconds until "Halt" switches it off after 105. In second 105 both want to run. "Halt" stands above and is quicker, so the last one does not come. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 308

> **They ask:** After 300 seconds my ally, player 3 (your brother), should betray me and go over to player 2. I work with AoE2ScenarioParser.

**Vitruvius:** Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState, ObjectType

betray = tm.add_trigger("Betrayal")
betray.new_condition.timer(timer=300)
for a, b in ((PlayerId.ONE, PlayerId.THREE), (PlayerId.THREE, PlayerId.ONE)):
    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)
for a, b in ((PlayerId.TWO, PlayerId.THREE), (PlayerId.THREE, PlayerId.TWO)):
    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ALLY)
betray.new_effect.attack_move(source_player=PlayerId.THREE, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
betray.new_effect.send_chat(source_player=PlayerId.ONE, message="Gold weighs more than oaths.")
```

A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.

---

### 309

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=60)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=120)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 2.

"Wave" runs every 60 seconds until "Halt" switches it off after 120. In second 120 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 310

> **They ask:** What is POWER after 35 seconds?
>
> ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=1)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=30)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=3)
> ```

**Vitruvius:** 5. The effects of a trigger run one after the other, from the top: 1, then 2, then 5. In the other order it would be 8.

---

### 311

> **They ask:** Soldiers of player 1 at the spring should be healed by 10 hit points every 2 seconds.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

**1. "Healing spring"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 2 seconds
- Effect: Heal Object: Quantity 10, Source Player Player 1, Area from 37, 17 to 43, 23, Object Type Military

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 312

> **They ask:** A monk and an archer stand in the area, nobody else. Does the gate open?
>
> **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: And
> - Condition: Objects In Area: Quantity 1, Object Knight, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."

**Vitruvius:** Yes. The trigger asks for: (monk and knight) together, or archer. `And` binds more tightly than `Or`.

---

### 313

> **They ask:** **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 120 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 30 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Send Chat: Source Player Player 1, Message "A rider comes from the north."
>
> When does the message "A rider comes from the north." appear?

**Vitruvius:** After 160 seconds, that is 2 minutes and 40 seconds.

Each timer begins when its trigger is switched on. "First" is done after 120 seconds and wakes "Second", which waits 30 more; then "Third" waits 10: 120 + 30 + 10 = 160.

---

### 314

> **They ask:** My scenario should begin with the camera at 43, 22 and a population limit of 200 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 43, 22
player.population_cap = 200
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 315

> **They ask:** 3 round islands for a naval scenario, 168 tiles, one for each player. With Python.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 168
islands = [(42, 42), (126, 42), (84, 126)]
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

### 316

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 10, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 5 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POINTS

**Vitruvius:** After 11 seconds.

"Pay" adds 5 every 5 seconds. To reach 10 it must run 2 times, for 1 times give only 5: 2 x 5 = 10. "End" stands **above** "Pay", so in second 10 it has already looked, and sees the new number one second later.

---

### 317

> **They ask:** A square palisade around 30, 50, 10 tiles from the middle to each side, for player 2, with an opening of 3 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 30, 50, 10, 1
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.PALISADE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 318

> **They ask:** 8 players, and whoever first reaches the temple wins. Do I need 8 triggers? In Python, please.

**Vitruvius:** Yes, one for each player, but you need not write them 8 times: a loop does it.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

for player in PlayerId.all(exclude_gaia=True)[:8]:
    win = tm.add_trigger(f"Player {player} arrives")
    win.new_condition.objects_in_area(source_player=player, quantity=1, area_x1=67, area_y1=37, area_x2=73, area_y2=43)
    win.new_effect.declare_victory(source_player=player, enabled=True)
```

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 319

> **They ask:** You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 6, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Change Variable: Quantity 4, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
>
> What is POWER after 25 seconds?

**Vitruvius:** 20. The effects of a trigger run one after the other, from the top: 6, then 10, then 20. In the other order it would be 16.

---

### 320

> **They ask:** I need a round lake at 40, 40, 36 tiles across, with a beach and 4 shoals of fish. With AoE2ScenarioParser.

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

for i in range(4):
    angle = 2 * math.pi * i / 4
    fish_x, fish_y = 40 + 9 * math.cos(angle), 40 + 9 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 18 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 321

> **They ask:** 6 players, and whoever first reaches the temple wins. Do I need 6 triggers? In Python, please.

**Vitruvius:** Yes, one for each player, but you need not write them 6 times: a loop does it.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

for player in PlayerId.all(exclude_gaia=True)[:6]:
    win = tm.add_trigger(f"Player {player} arrives")
    win.new_condition.objects_in_area(source_player=player, quantity=1, area_x1=69, area_y1=39, area_x2=71, area_y2=41)
    win.new_effect.declare_victory(source_player=player, enabled=True)
```

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 322

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=10)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=5)
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=10)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```

**Vitruvius:** After 20 seconds.

"Pay" adds 5 every 10 seconds. To reach 10 it must run 2 times, for 1 times give only 5: 2 x 10 = 20. "End" stands below "Pay" and sees the new number in the same second.

---

### 323

> **They ask:** How many spearmen appear in all?
>
> **1. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"
>
> **2. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 10 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

**Vitruvius:** 1.

"Wave" runs every 10 seconds until "Halt" switches it off after 20. In second 20 both want to run. "Halt" stands above and is quicker, so the last one does not come. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 324

> **They ask:** **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bells ring."
> - Effect: Activate Trigger: Trigger "Early"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 15 seconds
> - Effect: Send Chat: Source Player Player 1, Message "A rider comes from the north."
>
> Will "A rider comes from the north." ever appear, and when?

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 325

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.trigger_lists import Operation
>
> power = tm.add_variable("POWER").variable_id
>
> begin = tm.add_trigger("Begin")
> begin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity=1)
>
> grow = tm.add_trigger("Grow")
> grow.new_condition.timer(timer=30)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=3)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> ```
>
> What is POWER after 35 seconds?

**Vitruvius:** 8. The effects of a trigger run one after the other, from the top: 1, then 4, then 8. In the other order it would be 5.

---

### 326

> **They ask:** I need a round lake at 40, 40, 20 tiles across, with a beach and 6 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 40, tile.y - 40)
    if far <= 10:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 11.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(6):
    angle = 2 * math.pi * i / 6
    fish_x, fish_y = 40 + 5 * math.cos(angle), 40 + 5 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 10 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 327

> **They ask:** When does the message "The harvest is in." appear?
>
> **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 15 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The harvest is in."

**Vitruvius:** After 55 seconds.

Each timer begins when its trigger is switched on. "First" is done after 20 seconds and wakes "Second", which waits 20 more; then "Third" waits 15: 20 + 20 + 15 = 55.

---

### 328

> **They ask:** A square palisade around 30, 50, 8 tiles from the middle to each side, for player 2, with an opening of 5 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 30, 50, 8, 2
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.PALISADE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 329

> **They ask:** My boss should call 6 legionaries when he falls below 80 hit points, and 6 more below 30. In Python, please.

**Vitruvius:** Two triggers that watch his hit points. They do not loop, so each help comes once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison
from AoE2ScenarioParser.datasets.units import UnitInfo

boss = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == UnitInfo.KNIGHT.ID)

for limit, words in ((80, "You are stronger than you look."), (30, "To me, my guards! All of you!")):
    phase = tm.add_trigger(f"Below {limit}")
    phase.new_condition.object_hp(unit_object=boss.reference_id, comparison=Comparison.LESS, quantity=limit)
    phase.new_effect.send_chat(source_player=PlayerId.ONE, message=words)
    for i in range(6):
        phase.new_effect.create_object(object_list_unit_id=UnitInfo.LEGIONARY.ID, source_player=PlayerId.TWO, location_x=48 + i, location_y=36)
```

He needs more than 80 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

### 330

> **They ask:** What is POWER after 15 seconds?
>
> You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 1, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Variable: Quantity 3, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER

**Vitruvius:** 8. The effects of a trigger run one after the other, from the top: 1, then 4, then 8. In the other order it would be 5.

---

### 331

> **They ask:** Player 1 must not be able to train archers and knights, and not build stone walls.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.units import UnitInfo

player = scenario.player_manager.players[1]
player.disabled_units = [UnitInfo.ARCHER.ID, UnitInfo.KNIGHT.ID]
player.disabled_buildings = [BuildingInfo.STONE_WALL.ID]
```

This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

[Back to the list](README.md)
