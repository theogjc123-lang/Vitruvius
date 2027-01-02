# scenario_practice_v1, page 4 of 5

### 205

> **They ask:** Scenario: player 1 Huns, player 2 Romans, both start in the Feudal Age with 100 food, 800 wood, 800 gold and 100 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.HUNS), (PlayerId.TWO, Civilization.ROMANS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.FEUDAL_AGE
    player.food, player.wood, player.gold, player.stone = 100, 800, 800, 100
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 206

> **They ask:** Will "The bridge is down." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=60)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The harvest is in.")
> early.new_effect.activate_trigger(trigger_id=late.trigger_id)
>
> late.new_condition.timer(timer=15)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down.")
> ```

**Vitruvius:** Yes, after 75 seconds, that is 1 minute and 15 seconds. "Late" begins switched off; "Early" wakes it after 60 seconds, and only then do its own 15 seconds begin.

---

### 207

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 15 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 45 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 3.

"Wave" runs every 15 seconds until "Halt" switches it off after 45. In second 45 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 208

> **They ask:** Scenario: player 1 Goths, player 2 Britons, both start in the Feudal Age with 800 food, 500 wood, 1000 gold and 100 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.GOTHS), (PlayerId.TWO, Civilization.BRITONS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.FEUDAL_AGE
    player.food, player.wood, player.gold, player.stone = 800, 500, 1000, 100
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 209

> **They ask:** Whoever holds the old mill should get 30 food every 10 seconds. If both players have soldiers there, nobody gets anything.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

**1. "Income ONE"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 36, 16 to 44, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 36, 16 to 44, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 30, Resource Food, Source Player Player 1, Operation Add

**2. "Income TWO"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 36, 16 to 44, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 36, 16 to 44, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 30, Resource Food, Source Player Player 2, Operation Add

The timer does not begin anew when the place is taken. Whoever arrives after the 10 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 210

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=30)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=187)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 6.

"Wave" runs every 30 seconds until "Halt" switches it off after 187. That leaves room for 6: the last one comes at 180 seconds.

---

### 211

> **They ask:** Every 90 seconds the player must pay 100 gold to player 2. If he cannot, there is war.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

**1. "Tax day"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 90 seconds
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

### 212

> **They ask:** What is POWER after 35 seconds?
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
> grow.new_condition.timer(timer=30)
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=3)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> ```

**Vitruvius:** 14. The effects of a trigger run one after the other, from the top: 4, then 7, then 14. In the other order it would be 11.

---

### 213

> **They ask:** Whoever holds the old mill should get 20 food every 20 seconds. If both players have soldiers there, nobody gets anything.

**Vitruvius:** The same trigger for both players, each with the other as his rival.

**1. "Income ONE"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 20 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 16, 16 to 24, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 16, 16 to 24, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 20, Resource Food, Source Player Player 1, Operation Add

**2. "Income TWO"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 20 seconds
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 16, 16 to 24, 24, Object Type Military
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 16, 16 to 24, 24, Object Type Military, Inverted on
- Effect: Modify Resource: Quantity 20, Resource Food, Source Player Player 2, Operation Add

The timer does not begin anew when the place is taken. Whoever arrives after the 20 seconds are over is paid at once. If that troubles you, count the seconds in a variable.

---

### 214

> **They ask:** You need the variable POINTS.
>
> **1. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 30 seconds
> - Effect: Change Variable: Quantity 1, Operation Add, Variable POINTS
>
> **2. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 10, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> When does the game end?

**Vitruvius:** After 300 seconds, that is 5 minutes.

"Pay" adds 1 every 30 seconds. To reach 10 it must run 10 times: 10 x 30 = 300. "End" stands below "Pay" and sees the new number in the same second.

---

### 215

> **They ask:** Every 60 seconds the player must pay 150 wood to player 2. If he cannot, there is war.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

**1. "Tax day"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Effect: Activate Trigger: Trigger "He cannot pay"
- Effect: Activate Trigger: Trigger "He pays"

**2. "He cannot pay"** (Enabled **off**, Looping off)
- Condition: Accumulate Attribute: Quantity 150, Resource Wood, Source Player Player 1, Inverted on
- Effect: Deactivate Trigger: Trigger "He pays"
- Effect: Deactivate Trigger: Trigger "Tax day"
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 1, Target Player Player 2
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 2, Target Player Player 1

**3. "He pays"** (Enabled **off**, Looping off)
- Condition: Accumulate Attribute: Quantity 150, Resource Wood, Source Player Player 1
- Effect: Deactivate Trigger: Trigger "He cannot pay"
- Effect: Tribute: Quantity 150, Resource Wood, Source Player Player 1, Target Player Player 2

Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.

---

### 216

> **They ask:** Will "The gate opens." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=20)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> early.new_effect.activate_trigger(trigger_id=late.trigger_id)
>
> late.new_condition.timer(timer=15)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```

**Vitruvius:** Yes, after 35 seconds. "Late" begins switched off; "Early" wakes it after 20 seconds, and only then do its own 15 seconds begin.

---

### 217

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 20 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 65 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 3.

"Wave" runs every 20 seconds until "Halt" switches it off after 65. That leaves room for 3: the last one comes at 60 seconds.

---

### 218

> **They ask:** My scenario should begin with the camera at 37, 16 and a population limit of 100 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 37, 16
player.population_cap = 100
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 219

> **They ask:** My scenario should begin with the camera at 62, 42 and a population limit of 100 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 62, 42
player.population_cap = 100
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 220

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=45)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=183)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 4.

"Wave" runs every 45 seconds until "Halt" switches it off after 183. That leaves room for 4: the last one comes at 180 seconds.

---

### 221

> **They ask:** When does the game end?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> points = tm.add_variable("POINTS").variable_id
>
> end = tm.add_trigger("End")
> end.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity=20)
> end.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
>
> pay = tm.add_trigger("Pay", looping=True)
> pay.new_condition.timer(timer=5)
> pay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity=3)
> ```

**Vitruvius:** After 36 seconds.

"Pay" adds 3 every 5 seconds. To reach 20 it must run 7 times, for 6 times give only 18: 7 x 5 = 35. "End" stands **above** "Pay", so in second 35 it has already looked, and sees the new number one second later.

---

### 222

> **They ask:** When does the message "They have crossed the river." appear?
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
> second.new_condition.timer(timer=60)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=30)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="They have crossed the river.")
> ```

**Vitruvius:** After 120 seconds, that is 2 minutes.

Each timer begins when its trigger is switched on. "First" is done after 30 seconds and wakes "Second", which waits 60 more; then "Third" waits 30: 30 + 60 + 30 = 120.

---

### 223

> **They ask:** 4 round islands for a naval scenario, 168 tiles, one for each player. With Python.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 168
islands = [(42, 42), (126, 42), (42, 126), (126, 126)]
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

### 224

> **They ask:** How do I raise a hill of height 3 at 30, 50 with Python? Flat on top.

**Vitruvius:** ```python
mm = scenario.map_manager
mm.set_elevation(3, 26, 46, 34, 54)
```

The square you name becomes the flat top, 9 tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 225

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> halt = tm.add_trigger("Halt")
> halt.new_condition.timer(timer=82)
>
> wave = tm.add_trigger("Wave", looping=True)
> wave.new_condition.timer(timer=15)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
>
> halt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)
> ```
>
> How many spearmen appear in all?

**Vitruvius:** 5.

"Wave" runs every 15 seconds until "Halt" switches it off after 82. That leaves room for 5: the last one comes at 75 seconds.

---

### 226

> **They ask:** Every 90 seconds the player must pay 50 food to player 2. If he cannot, there is war. In Python, please.

**Vitruvius:** The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, DiplomacyState

due = tm.add_trigger("Tax day", looping=True)
war = tm.add_trigger("He cannot pay", enabled=False)
pay = tm.add_trigger("He pays", enabled=False)

due.new_condition.timer(timer=90)
due.new_effect.activate_trigger(trigger_id=war.trigger_id)
due.new_effect.activate_trigger(trigger_id=pay.trigger_id)

war.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=50, inverted=True)
war.new_effect.deactivate_trigger(trigger_id=pay.trigger_id)
war.new_effect.deactivate_trigger(trigger_id=due.trigger_id)
for a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    war.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)

pay.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=50)
pay.new_effect.deactivate_trigger(trigger_id=war.trigger_id)
pay.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.FOOD_STORAGE, quantity=50)
```

Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.

---

### 227

> **They ask:** Draw a old, broken road from 10, 60 to 70, 15 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 60), (70, 15)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD_BROKEN
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 228

> **They ask:** When my king stands on the old stone, a hidden door should open in the wall of player 2. In Python, please.

**Vitruvius:** The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo

secret = tm.add_trigger("Secret door")
secret.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=19, area_y1=59, area_x2=21, area_y2=61)
secret.new_effect.remove_object(source_player=PlayerId.TWO, object_list_unit_id=BuildingInfo.STONE_WALL.ID,
                                area_x1=39, area_y1=40, area_x2=41, area_y2=40)
secret.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=40, scroll=True, quantity=2)
secret.new_effect.send_chat(source_player=PlayerId.ONE, message="Stone grinds on stone.")
```

The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.

---

### 229

> **They ask:** How do I set up 2 against 2 in a scenario with Python? Players 1 and 2 are allies, and so are 3 and 4.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState

pm = scenario.player_manager
pm.active_players = 4
teams = [[1, 2], [3, 4]]
for team in teams:
    for player in team:
        for other in range(1, 5):
            if other != player:
                stance = DiplomacyState.ALLY if other in team else DiplomacyState.ENEMY
                pm.players[player].set_player_diplomacy(other, stance)
```

Each player has his own list of stances, so every friendship must be written down twice, once on each side. The loop takes care of that. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 230

> **They ask:** 6 players, and whoever first reaches the temple wins. Do I need 6 triggers?

**Vitruvius:** Yes, one for each player, but you need not write them 6 times: a loop does it.

**1. "Player 1 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Player 2 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 2, Enabled on

**3. "Player 3 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 3, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 3, Enabled on

**4. "Player 4 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 4, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 4, Enabled on

**5. "Player 5 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 5, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 5, Enabled on

**6. "Player 6 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 6, Area from 39, 39 to 41, 41
- Effect: Declare Victory: Source Player Player 6, Enabled on

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 231

> **They ask:** My hero (a centurion) should have 2 lives. When he dies he comes back at the camp, and after the last one it is over.

**Vitruvius:** The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.

You need the variable LIVES.

**1. "Begin"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 2, Operation Set, Variable LIVES

**2. "He returns"** (Enabled on, Looping **on**, Display on Screen on)
- Short Description: "Lives: <LIVES>"
- Condition: Own Fewer Objects: Quantity 0, Object Centurion, Source Player Player 1
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Larger
- Effect: Change Variable: Quantity 1, Operation Subtract, Variable LIVES
- Effect: Create Object: Object Centurion, Source Player Player 1, Location 20, 60

**3. "Over"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 1, Variable LIVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Object Centurion, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

He must be the only centurion of the player, or his death goes unnoticed.

---

### 232

> **They ask:** Will "The gate opens." ever appear, and when?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> early = tm.add_trigger("Early")
> late = tm.add_trigger("Late", enabled=False)
>
> early.new_condition.timer(timer=60)
> early.new_effect.send_chat(source_player=PlayerId.ONE, message="The king is awake.")
>
> late.new_condition.timer(timer=15)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 233

> **They ask:** Where do I write the texts with Python: the task "Hold the bridge until the sun is high.", the words after a victory and after a defeat?

**Vitruvius:** ```python
messages = scenario.message_manager
messages.instructions = "Hold the bridge until the sun is high."
messages.victory = "The bridge fell behind you, and Rome stands."
messages.loss = "They are across the river."
messages.hints = "Look at the map before you march."
```

These are the fields of the Messages tab. The objectives that are ticked off during the game are something else: they come from triggers with "Display as objective". With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 234

> **They ask:** After 240 seconds my ally, player 3 (Segestes), should betray me and go over to player 2.

**Vitruvius:** Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.

**1. "Betrayal"** (Enabled on, Looping off)
- Condition: Timer: Timer 240 seconds
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 1, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Enemy, Source Player Player 3, Target Player Player 1
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 3
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 3, Target Player Player 2
- Effect: Attack Move: Source Player Player 3, Location 40, 40, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "Gold weighs more than oaths."

A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.

---

### 235

> **They ask:** Scenario: player 1 Romans, player 2 Franks, both start in the Dark Age with 2000 food, 1000 wood, 500 gold and 500 stone. Python code?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.players import PlayerId

players = scenario.player_manager.players
for number, civilization in ((PlayerId.ONE, Civilization.ROMANS), (PlayerId.TWO, Civilization.FRANKS)):
    player = players[number]
    player.civilization = civilization
    player.lock_civ = True
    player.starting_age = StartingAge.DARK_AGE
    player.food, player.wood, player.gold, player.stone = 2000, 1000, 500, 500
```

With `lock_civ` nobody can choose another people before the game begins. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 236

> **They ask:** You need the variable POWER.
>
> **1. "Begin"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 4, Operation Set, Variable POWER
>
> **2. "Grow"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Variable: Quantity 10, Operation Add, Variable POWER
> - Effect: Change Variable: Quantity 2, Operation Multiply, Variable POWER
>
> What is POWER after 15 seconds?

**Vitruvius:** 28. The effects of a trigger run one after the other, from the top: 4, then 14, then 28. In the other order it would be 18.

---

### 237

> **They ask:** Python script for a winding river through the middle of my scenario map (168 tiles), with 2 fords please.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
mm.map_size = 168
fords = [56, 112]
for tile in mm.terrain:
    middle = 84 + 5 * math.sin(tile.x / 12)                 # the river winds a little
    far = abs(tile.y - middle)
    if far <= 3:
        ford = any(abs(tile.x - x) <= 3 for x in fords)
        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW
    elif far <= 4.5:
        tile.terrain_id = TerrainId.BEACH
```

The river runs across the whole map, and one can cross it only at the 2 fords. `SHALLOWS` is the water through which soldiers can walk. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 238

> **They ask:** Draw a paved road from 15, 40 to 65, 50 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (15, 40), (65, 50)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 239

> **They ask:** Draw a old, broken road from 15, 40 to 65, 50 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (15, 40), (65, 50)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD_BROKEN
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 240

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 45 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 95 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 2.

"Wave" runs every 45 seconds until "Halt" switches it off after 95. That leaves room for 2: the last one comes at 90 seconds.

---

### 241

> **They ask:** **1. "Gate"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 40, 40
> - Condition: Or
> - Condition: Objects In Area: Quantity 1, Object Archer, Source Player Player 1, Area from 30, 30 to 40, 40
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> A king and an archer stand in the area, nobody else. Does the gate open?

**Vitruvius:** No. The trigger asks for: the monk in any case, and (king or archer). The `Or` joins only its two neighbours. What stands without a joint must always be true.

---

### 242

> **They ask:** Draw a dirt road from 10, 60 to 70, 15 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 60), (70, 15)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.DIRT_1
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 243

> **They ask:** Soldiers of player 1 at the spring should be healed by 5 hit points every 2 seconds. I work with AoE2ScenarioParser.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

heal = tm.add_trigger("Healing spring", looping=True)
heal.new_condition.timer(timer=2)
heal.new_effect.heal_object(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=27, area_y1=27, area_x2=33, area_y2=33)
```

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 244

> **They ask:** I need a round lake at 40, 40, 16 tiles across, with a beach and 8 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 40, tile.y - 40)
    if far <= 8:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 9.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(8):
    angle = 2 * math.pi * i / 8
    fish_x, fish_y = 40 + 4 * math.cos(angle), 40 + 4 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 8 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 245

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 15 seconds
> - Effect: Change Variable: Quantity 1, Operation Add, Variable POINTS
>
> **2. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 15, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on

**Vitruvius:** After 225 seconds, that is 3 minutes and 45 seconds.

"Pay" adds 1 every 15 seconds. To reach 15 it must run 15 times: 15 x 15 = 225. "End" stands below "Pay" and sees the new number in the same second.

---

### 246

> **They ask:** 2 players, and whoever first reaches the temple wins. Do I need 2 triggers?

**Vitruvius:** Yes, one for each player, but you need not write them twice: a loop does it.

**1. "Player 1 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 68, 38 to 72, 42
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Player 2 arrives"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 2, Area from 68, 38 to 72, 42
- Effect: Declare Victory: Source Player Player 2, Enabled on

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 247

> **They ask:** Will "Smoke over the hills!" ever appear, and when?
>
> **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bridge is down."
> - Effect: Activate Trigger: Trigger "Early"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 40 seconds
> - Effect: Send Chat: Source Player Player 1, Message "Smoke over the hills!"

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 248

> **They ask:** When does the game end?
>
> You need the variable POINTS.
>
> **1. "End"** (Enabled on, Looping off)
> - Condition: Variable Value: Quantity 10, Variable POINTS, Comparison Larger Or Equal
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Pay"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 30 seconds
> - Effect: Change Variable: Quantity 5, Operation Add, Variable POINTS

**Vitruvius:** After 61 seconds, that is 1 minute and 1 second.

"Pay" adds 5 every 30 seconds. To reach 10 it must run 2 times, for 1 times give only 5: 2 x 30 = 60. "End" stands **above** "Pay", so in second 60 it has already looked, and sees the new number one second later.

---

### 249

> **They ask:** How do I put a belt of pine forest, 3 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 3:
        tile.terrain_id = TerrainId.FOREST_PINE
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 3 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 250

> **They ask:** How do I put a belt of pine forest, 5 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 5:
        tile.terrain_id = TerrainId.FOREST_PINE
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 5 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 251

> **They ask:** With a chance of 60 percent "Merchants bring you 200 gold." should appear, otherwise "The oracle smiles.", and only one of them.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

**1. "Left"** (Enabled on, Looping off)
- Condition: Chance: Quantity 60
- Effect: Deactivate Trigger: Trigger "Right"
- Effect: Send Chat: Source Player Player 1, Message "Merchants bring you 200 gold."

**2. "Right"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Deactivate Trigger: Trigger "Left"
- Effect: Send Chat: Source Player Player 1, Message "The oracle smiles."

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 252

> **They ask:** **1. "Early"** (Enabled on, Looping off)
> - Condition: Timer: Timer 30 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bells ring."
> - Effect: Activate Trigger: Trigger "Early"
>
> **2. "Late"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 5 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The gate opens."
>
> Will "The gate opens." ever appear, and when?

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 253

> **They ask:** A square stone wall around 30, 50, 8 tiles from the middle to each side, for player 2, with an opening of 5 tiles.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId

x, y, r, half = 30, 50, 8, 2
ring = {(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)} | {(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}
opening = {(x + i, y - r) for i in range(-half, half + 1)}
for tile_x, tile_y in sorted(ring - opening):
    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.STONE_WALL.ID, tile_x + .5, tile_y + .5)
```

The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 254

> **They ask:** Draw a paved road from 10, 60 to 70, 15 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (10, 60), (70, 15)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.ROAD
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 255

> **They ask:** A knight and an archer stand in the area, nobody else. Does the gate open?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = tm.add_trigger("Gate")
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KNIGHT.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_condition.or_()
> gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)
> gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")
> ```

**Vitruvius:** No. The trigger asks for: the monk in any case, and (knight or archer). The `Or` joins only its two neighbours. What stands without a joint must always be true.

---

### 256

> **They ask:** **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Activate Trigger: Trigger "Second"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Activate Trigger: Trigger "Third"
>
> **3. "Third"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 90 seconds
> - Effect: Send Chat: Source Player Player 1, Message "The bells ring."
>
> When does the message "The bells ring." appear?

**Vitruvius:** After 240 seconds, that is 4 minutes.

Each timer begins when its trigger is switched on. "First" is done after 90 seconds and wakes "Second", which waits 60 more; then "Third" waits 90: 90 + 60 + 90 = 240.

---

### 257

> **They ask:** 8 players, and whoever first reaches the temple wins. Do I need 8 triggers? In Python, please.

**Vitruvius:** Yes, one for each player, but you need not write them 8 times: a loop does it.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

for player in PlayerId.all(exclude_gaia=True)[:8]:
    win = tm.add_trigger(f"Player {player} arrives")
    win.new_condition.objects_in_area(source_player=player, quantity=1, area_x1=39, area_y1=69, area_x2=41, area_y2=71)
    win.new_effect.declare_victory(source_player=player, enabled=True)
```

If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.

---

### 258

> **They ask:** My boss should call 4 spearmen when he falls below 80 hit points, and 4 more below 30. In Python, please.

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
    for i in range(4):
        phase.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=48 + i, location_y=36)
```

He needs more than 80 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

### 259

> **They ask:** Soldiers of player 1 at the spring should be healed by 10 hit points every 10 seconds.

**Vitruvius:** One looping trigger whose effect reaches only the area around the spring.

**1. "Healing spring"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 10 seconds
- Effect: Heal Object: Quantity 10, Source Player Player 1, Area from 27, 27 to 33, 33, Object Type Military

For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.

---

### 260

> **They ask:** ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> second = tm.add_trigger("Second", enabled=False)
> third = tm.add_trigger("Third", enabled=False)
>
> first.new_condition.timer(timer=120)
> first.new_effect.activate_trigger(trigger_id=second.trigger_id)
>
> second.new_condition.timer(timer=75)
> second.new_effect.activate_trigger(trigger_id=third.trigger_id)
>
> third.new_condition.timer(timer=75)
> third.new_effect.send_chat(source_player=PlayerId.ONE, message="Smoke over the hills!")
> ```
>
> When does the message "Smoke over the hills!" appear?

**Vitruvius:** After 270 seconds, that is 4 minutes and 30 seconds.

Each timer begins when its trigger is switched on. "First" is done after 120 seconds and wakes "Second", which waits 75 more; then "Third" waits 75: 120 + 75 + 75 = 270.

---

### 261

> **They ask:** When my scout stands on the old stone, a hidden door should open in the wall of player 2. I work with AoE2ScenarioParser.

**Vitruvius:** The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo

secret = tm.add_trigger("Secret door")
secret.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.SCOUT_CAVALRY.ID, quantity=1, area_x1=59, area_y1=19, area_x2=61, area_y2=21)
secret.new_effect.remove_object(source_player=PlayerId.TWO, object_list_unit_id=BuildingInfo.STONE_WALL.ID,
                                area_x1=39, area_y1=40, area_x2=41, area_y2=40)
secret.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=40, scroll=True, quantity=2)
secret.new_effect.send_chat(source_player=PlayerId.ONE, message="Stone grinds on stone.")
```

The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.

---

### 262

> **They ask:** My scenario should begin with the camera at 57, 62 and a population limit of 200 for player 1.

**Vitruvius:** ```python
player = scenario.player_manager.players[1]
player.initial_camera_x, player.initial_camera_y = 57, 62
player.population_cap = 200
```

Point the camera at what matters in the first ten seconds, not at the middle of the map. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 263

> **They ask:** Scatter 60 single trees over my 120 x 120 scenario, but keep the middle free for the town, and not on top of each other.

**Vitruvius:** ```python
import random
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId

mm, um = scenario.map_manager, scenario.unit_manager
mm.map_size = 120
dice = random.Random(73)
taken = {(int(u.x), int(u.y)) for units in um.units for u in units}
free = [(x, y) for x in range(2, 118) for y in range(2, 118)
        if (x, y) not in taken and max(abs(x - 60), abs(y - 60)) > 12]
for x, y in dice.sample(free, 60):
    um.add_unit(PlayerId.GAIA, OtherInfo.TREE_OAK.ID, x + .5, y + .5)
```

First the script lists all free tiles, then it draws 60 different ones, so no two trees can share a tile. The number in `random.Random(73)` decides the draw: the same number gives the same wood each time, another number another wood. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 264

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
> grow.new_effect.change_variable(variable=power, operation=Operation.ADD, quantity=10)
> grow.new_effect.change_variable(variable=power, operation=Operation.MULTIPLY, quantity=2)
> ```

**Vitruvius:** 22. The effects of a trigger run one after the other, from the top: 1, then 11, then 22. In the other order it would be 12.

---

### 265

> **They ask:** Will "The bridge is down." ever appear, and when?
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
> late.new_condition.timer(timer=40)
> late.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down.")
> ```

**Vitruvius:** No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".

---

### 266

> **They ask:** How many spearmen appear in all?
>
> **1. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 30 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> **2. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 120 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"

**Vitruvius:** 4.

"Wave" runs every 30 seconds until "Halt" switches it off after 120. In second 120 both want to run. "Wave" stands above, so its last spearman still comes. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 267

> **They ask:** I need a round lake at 45, 35, 20 tiles across, with a beach and 4 shoals of fish. With AoE2ScenarioParser.

**Vitruvius:** ```python
import math
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
for tile in mm.terrain:
    far = math.hypot(tile.x - 45, tile.y - 35)
    if far <= 10:
        tile.terrain_id = TerrainId.WATER_SHALLOW
    elif far <= 11.5:
        tile.terrain_id = TerrainId.BEACH

for i in range(4):
    angle = 2 * math.pi * i / 4
    fish_x, fish_y = 45 + 5 * math.cos(angle), 35 + 5 * math.sin(angle)
    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)
```

Every tile asks how far it is from the middle: up to 10 it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 268

> **They ask:** Draw a dirt road from 15, 40 to 65, 50 on my scenario map, two tiles wide. Python.

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
(x1, y1), (x2, y2) = (15, 40), (65, 50)
steps = max(abs(x2 - x1), abs(y2 - y1))
for i in range(steps + 1):
    x = round(x1 + (x2 - x1) * i / steps)
    y = round(y1 + (y2 - y1) * i / steps)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide
        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.DIRT_1
```

The script walks from one end to the other in steps of at most one tile, so the road has no gaps. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 269

> **They ask:** **1. "Halt"** (Enabled on, Looping off)
> - Condition: Timer: Timer 300 seconds
> - Effect: Deactivate Trigger: Trigger "Wave"
>
> **2. "Wave"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 60 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50
>
> How many spearmen appear in all?

**Vitruvius:** 4.

"Wave" runs every 60 seconds until "Halt" switches it off after 300. In second 300 both want to run. "Halt" stands above and is quicker, so the last one does not come. If you do not want to think about such things, let "Halt" come a few seconds later.

---

### 270

> **They ask:** With a chance of 25 percent "Envoys arrive with gifts." should appear, otherwise "The oracle is silent.", and only one of them.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

**1. "Left"** (Enabled on, Looping off)
- Condition: Chance: Quantity 25
- Effect: Deactivate Trigger: Trigger "Right"
- Effect: Send Chat: Source Player Player 1, Message "Envoys arrive with gifts."

**2. "Right"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Deactivate Trigger: Trigger "Left"
- Effect: Send Chat: Source Player Player 1, Message "The oracle is silent."

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 271

> **They ask:** How do I put a belt of jungle forest, 3 tiles wide, around my whole scenario map with Python?

**Vitruvius:** ```python
from AoE2ScenarioParser.datasets.terrains import TerrainId

mm = scenario.map_manager
last = mm.map_size - 1
for tile in mm.terrain:
    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge
    if edge < 3:
        tile.terrain_id = TerrainId.FOREST_JUNGLE
```

`edge` is the distance to the nearest edge of the map, and whatever is closer than 3 becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop. With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.

---

### 272

> **They ask:** With a chance of 25 percent "The oracle smiles." should appear, otherwise "Envoys arrive with gifts.", and only one of them. I work with AoE2ScenarioParser.

**Vitruvius:** Two triggers, and whichever runs first switches the other off.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

left = tm.add_trigger("Left")
right = tm.add_trigger("Right")

left.new_condition.chance(quantity=25)
left.new_effect.deactivate_trigger(trigger_id=right.trigger_id)
left.new_effect.send_chat(source_player=PlayerId.ONE, message="The oracle smiles.")

right.new_effect.deactivate_trigger(trigger_id=left.trigger_id)
right.new_effect.send_chat(source_player=PlayerId.ONE, message="Envoys arrive with gifts.")
```

"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".

---

### 273

> **They ask:** My boss should call 6 archers when he falls below 80 hit points, and 6 more below 30. In Python, please.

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
        phase.new_effect.create_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.TWO, location_x=48 + i, location_y=36)
```

He needs more than 80 hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.

---

[Next page](scenario_practice_v1_05.md)
