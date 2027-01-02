# scenario_v1, page 1 of 5

### 1

> **They ask:** How do I give a losing player reinforcements? 5 cavalry archers when he is down to 5 soldiers, after 120 seconds at the earliest. Write it in Python.

**Vitruvius:** `Own Fewer Objects` means "at most": with 5, it is true at 5 soldiers as well as at none.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

relief = tm.add_trigger("Relief")
relief.new_condition.timer(timer=120)
relief.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5)
for i in range(5):
    relief.new_effect.create_object(object_list_unit_id=UnitInfo.CAVALRY_ARCHER.ID, source_player=PlayerId.ONE, location_x=40 + i % 3, location_y=70 + i // 3)
relief.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=70, scroll=True, quantity=2)
relief.new_effect.send_chat(source_player=PlayerId.ONE, message="Help has come!")
```

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 2

> **They ask:** What parameters can I give `new_effect.create_decision`?

**Vitruvius:** For the effect Create Decision, `new_effect.create_decision` takes: `decision_id`, `string_id`, `message`, `string_id_option1`, `message_option1`, `string_id_option2`, `message_option2`.

Fill in only those you need, always by name.

---

### 3

> **They ask:** Quest: gather 500 stone, give it away, and get Bloodlines for it.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his stone must begin again.

**1. "The gift"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Gather 500 stone for the king."
- Short Description: "Gather 500 stone."
- Condition: Accumulate Attribute: Quantity 500, Resource Stone, Source Player Player 1
- Effect: Tribute: Quantity 500, Resource Stone, Source Player Player 1, Target Player Gaia
- Effect: Research Technology: Source Player Player 1, Technology Bloodlines, Force Research Technology 0
- Effect: Send Chat: Source Player Player 1, Message "The king thanks you and teaches your people Bloodlines."

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Bloodlines, switch on `Force Technology` in the effect.

---

### 4

> **They ask:** When do I use the effect "Change Variable"?

**Vitruvius:** `Change Variable` sets a variable, or adds, subtracts, multiplies or divides.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_variable(variable=score.variable_id, operation=Operation.ADD, quantity=1)
```

---

### 5

> **They ask:** When do I use the effect "Heal Object"?

**Vitruvius:** `Heal Object` gives units back hit points. For a slow healing over time, change the regeneration rate with `Modify Attribute` instead.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.heal_object(selected_object_ids=hero.reference_id, quantity=20)
```

---

### 6

> **They ask:** 3 waves of 5 pikemen, one every 45 seconds, and when the last is beaten I win. I use AoE2ScenarioParser.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

waves = tm.add_variable("WAVES").variable_id

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
wave.new_condition.variable_value(variable=waves, comparison=Comparison.LESS, quantity=3)
for i in range(5):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.PIKEMAN.ID, source_player=PlayerId.TWO, location_x=68 + i % 3, location_y=68 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
wave.new_effect.change_variable(variable=waves, operation=Operation.ADD, quantity=1)

win = tm.add_trigger("All waves beaten")
win.new_condition.variable_value(variable=waves, comparison=Comparison.EQUAL, quantity=3)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 7

> **They ask:** A village of player 3 should become mine when I reach it.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

**1. "The village joins"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 15, 55 to 25, 65
- Effect: Change Ownership: Source Player Player 3, Target Player Player 1, Area from 11, 51 to 29, 69
- Effect: Send Chat: Source Player Player 1, Message "The village joins you."

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his.

---

### 8

> **They ask:** How do I make a short dialogue at the beginning? A monk speaks three lines. With Python, please.

**Vitruvius:** Each line is a trigger of its own, 10 seconds after the one before.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import PanelLocation
from AoE2ScenarioParser.datasets.units import UnitInfo

lines = [
    "The relic is gone.",
    "The door was not broken.",
    "So one of us has the key.",
]
for number, text in enumerate(lines):
    say = tm.add_trigger(f"Line {number + 1}")
    say.new_condition.timer(timer=3 + number * 10)
    say.new_effect.display_instructions(object_list_unit_id=UnitInfo.MONK.ID, source_player=PlayerId.ONE, display_time=9,
                                        instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)
```

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 9

> **They ask:** new_effect.set_player_visibility: what are the exact parameter names?

**Vitruvius:** For the effect Set Player Visibility, `new_effect.set_player_visibility` takes: `source_player`, `target_player`, `visibility_state`.

Fill in only those you need, always by name.

---

### 10

> **They ask:** What parameters can I give `new_effect.attack_move`?

**Vitruvius:** For the effect Attack Move, `new_effect.attack_move` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `location_object_reference`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 11

> **They ask:** What parameters can I give `new_effect.modify_resource_by_variable`?

**Vitruvius:** For the effect Modify Resource By Variable, `new_effect.modify_resource_by_variable` takes: `tribute_list`, `source_player`, `operation`, `variable`.

Fill in only those you need, always by name.

---

### 12

> **They ask:** How do I use OR in a trigger? Attack after 300 sec OR when 3 soldiers are in the area.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

**1. "Alarm"** (Enabled on, Looping off)
- Condition: Timer: Timer 300 seconds
- Condition: Or
- Condition: Objects In Area: Quantity 3, Source Player Player 1, Area from 25, 45 to 35, 55, Object Type Military
- Effect: Attack Move: Source Player Player 2, Location 30, 50, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "The garrison has seen you!"

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C.

---

### 13

> **They ask:** What parameters can I give `new_effect.enable_disable_technology`?

**Vitruvius:** For the effect Enable/Disable Technology, `new_effect.enable_disable_technology` takes: `source_player`, `technology`, `enabled`.

Fill in only those you need, always by name.

---

### 14

> **They ask:** What parameters can I give `new_effect.change_research_location`?

**Vitruvius:** For the effect Change Research Location, `new_effect.change_research_location` takes: `source_player`, `technology`, `object_list_unit_id_2`, `button_location`.

Fill in only those you need, always by name.

---

### 15

> **They ask:** change object description trigger effect, what is it for

**Vitruvius:** `Change Object Description` changes the text that describes a kind of unit.

---

### 16

> **They ask:** After I talk to the king the attack should come 30 seconds later, but it comes at once.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import DecisionOption
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> attack = tm.add_trigger("Attack")
> attack.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
> attack.new_condition.timer(timer=30)
> attack.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
> ```

**Vitruvius:** The timer counts from the moment when its trigger is switched on, and that was the start of the game. The 30 seconds are long over. Let the talk switch the attack on:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DecisionOption
from AoE2ScenarioParser.datasets.units import UnitInfo

attack = tm.add_trigger("Attack", enabled=False)

talk = tm.add_trigger("Talked")
talk.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
talk.new_effect.activate_trigger(trigger_id=attack.trigger_id)

attack.new_condition.timer(timer=30)
attack.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
```

Now the 30 seconds begin with the answer.

---

### 17

> **They ask:** When do I use the effect "Modify Resource"?

**Vitruvius:** `Modify Resource` sets, adds or takes a resource of a player.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=200)
```

---

### 18

> **They ask:** Modify Attribute or Modify Object Attribute?

**Vitruvius:** `Modify Attribute` changes the whole **kind**: all archers of this player, also those he trains later. `Modify Object Attribute` changes only **certain units** on the map, such as one hero.

If your Horatius is a centurion and there are twenty other centurions, you want the second.

---

### 19

> **They ask:** Which fields does `damage_object` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Damage Object, `new_effect.damage_object` takes: `quantity`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 20

> **They ask:** The garrison should march after 600 seconds, or earlier if 5 of my soldiers come close. I use AoE2ScenarioParser.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

alarm = tm.add_trigger("Alarm")
alarm.new_condition.timer(timer=600)
alarm.new_condition.or_()
alarm.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=35, area_y1=35, area_x2=45, area_y2=45)
alarm.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
alarm.new_effect.send_chat(source_player=PlayerId.ONE, message="The garrison has seen you!")
```

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 21

> **They ask:** Which fields does `bring_object_to_area` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Bring Object To Area, `new_condition.bring_object_to_area` takes: `unit_object`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `inverted`.

Fill in only those you need, always by name. The four `area_` fields go together.

---

### 22

> **They ask:** When do I use the effect "Kill Object"?

**Vitruvius:** `Kill Object` kills units, and they fall as in battle. `Remove Object` makes them vanish without that.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.kill_object(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, area_x1=36, area_y1=36, area_x2=44, area_y2=44)
```

---

### 23

> **They ask:** I want a survival mission: whoever still has his Town Center after 8 minutes wins. With a countdown on the screen. In the editor, no programming please.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

**1. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 8, Time Unit Minutes, Timer 1, Message "Hold out: <TIMER>"

**2. "Survive"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold your Town Center for 8 minutes."
- Short Description: "Hold your Town Center."
- Condition: Display Timer Triggered: Timer 1
- Effect: Declare Victory: Source Player Player 1, Enabled on

**3. "Lost"** (Enabled on, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Object Town Center, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

A player without any Town Center at the start would lose in the first second. Place one before you test.

---

### 24

> **They ask:** My boss (Brennus) shall surrender below 25 HP instead of dying. Afterwards we are allies. I use AoE2ScenarioParser.

**Vitruvius:** One condition looks at his hit points, the other makes sure that he still lives.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, DiplomacyState
from AoE2ScenarioParser.datasets.units import UnitInfo

foe = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == UnitInfo.KNIGHT.ID)

yields = tm.add_trigger("He yields")
yields.new_condition.object_hp(unit_object=foe.reference_id, comparison=Comparison.LESS, quantity=25)
yields.new_condition.destroy_object(unit_object=foe.reference_id, inverted=True)
for a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    yields.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ALLY)
yields.new_effect.send_chat(source_player=PlayerId.ONE, message="Enough! I yield.")
```

The stance must be changed twice, once for each side: the effect works in one direction only. A very strong blow can still kill him before the next second; give him more hit points if that happens. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 25

> **They ask:** How do I make the map dark after 120 seconds and bright again 60 seconds later, over and over? In the editor, no programming please.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

**1. "Dusk"** (Enabled on, Looping off)
- Condition: Timer: Timer 120 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Darkness
- Effect: Activate Trigger: Trigger "Dawn"

**2. "Dawn"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 60 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Default
- Effect: Activate Trigger: Trigger "Dusk"

A timer counts from the moment when its trigger is switched on. That is what makes this simple.

---

### 26

> **They ask:** Quest: gather 1000 food, give it away, and get Ballistics for it. Write it in Python.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his food must begin again.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute

quest = tm.add_trigger("The gift", description="Gather 1000 food for the king.", short_description="Gather 1000 food.",
                       display_as_objective=True, display_on_screen=True)
quest.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=1000)
quest.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.GAIA, tribute_list=Attribute.FOOD_STORAGE, quantity=1000)
quest.new_effect.research_technology(source_player=PlayerId.ONE, technology=TechInfo.BALLISTICS.ID)
quest.new_effect.send_chat(source_player=PlayerId.ONE, message="The king thanks you and teaches your people Ballistics.")
```

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Ballistics, switch on `Force Technology` in the effect. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 27

> **They ask:** How do I count how long a player holds an area? He needs 5 soldiers there for 60 seconds without a break.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

You need the variable SECONDS.

**1. "Hill held"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the hill for 60 seconds."
- Short Description: "Hill held: <SECONDS> of 60 seconds"
- Condition: Variable Value: Quantity 60, Variable SECONDS, Comparison Larger Or Equal
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Count"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 5, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable SECONDS

**3. "Hill left"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 5, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military, Inverted on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SECONDS

Writing `<SECONDS>` in the short description shows the player the value of the variable.

---

### 28

> **They ask:** enable/disable object trigger effect, what is it for

**Vitruvius:** `Enable/Disable Object` allows or forbids a player a kind of unit or building.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.enable_disable_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.ONE, enabled=False)
```

---

### 29

> **They ask:** How do I make a toll gate? 100 food, with a yes/no question. In the editor, no programming please.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

**1. "Shut"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Lock Gate: Units your Gate North To South

**2. "Ask"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 33, 37 to 39, 43, Object Type Military
- Condition: Accumulate Attribute: Quantity 100, Resource Food, Source Player Player 1
- Effect: Create Decision: Decision ID 1, Message "The gate opens for 100 food.", Option 1 "Pay", Option 2 "Turn back"

**3. "Paid"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Tribute: Quantity 100, Resource Food, Source Player Player 1, Target Player Player 2
- Effect: Unlock Gate: Units your Gate North To South

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more.

---

### 30

> **They ask:** How do I make a short dialogue at the beginning? A king speaks three lines. Write it in Python.

**Vitruvius:** Each line is a trigger of its own, 6 seconds after the one before.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import PanelLocation
from AoE2ScenarioParser.datasets.units import UnitInfo

lines = [
    "My sons are dead.",
    "The crown is heavy tonight.",
    "Bring me the man who opened the gate.",
]
for number, text in enumerate(lines):
    say = tm.add_trigger(f"Line {number + 1}")
    say.new_condition.timer(timer=3 + number * 6)
    say.new_effect.display_instructions(object_list_unit_id=UnitInfo.KING.ID, source_player=PlayerId.ONE, display_time=5,
                                        instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)
```

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 31

> **They ask:** The player has to bring his king to the camp and gets 200 gold for it. If the king dies, he loses. I work in the scenario editor.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

**1. "Reach the place"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Bring the king to the camp."
- Short Description: "Bring the king to the camp."
- Condition: Bring Object To Area: Unit your King, Area from 10, 10 to 14, 14
- Effect: Modify Resource: Quantity 200, Resource Gold, Source Player Player 1, Operation Add
- Effect: Send Chat: Source Player Player 1, Message "You have arrived. 200 gold for you."

**2. "The king is dead"** (Enabled on, Looping off)
- Condition: Destroy Object: Unit your King
- Effect: Declare Victory: Source Player Player 1, Enabled off

`Bring Object To Area` needs one certain unit, standing on the map already. So place the king first.

---

### 32

> **They ask:** How do I make a toll gate? 150 wood, with a yes/no question. With Python, please.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, DecisionOption, ObjectType

gate = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.GATE_NORTH_TO_SOUTH.ID)

shut = tm.add_trigger("Shut")
shut.new_effect.lock_gate(selected_object_ids=gate.reference_id)

ask = tm.add_trigger("Ask")
ask.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=33, area_y1=37, area_x2=39, area_y2=43)
ask.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.WOOD_STORAGE, quantity=150)
ask.new_effect.create_decision(decision_id=1, message="The gate opens for 150 wood.", message_option1="Pay", message_option2="Turn back")

paid = tm.add_trigger("Paid")
paid.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
paid.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.WOOD_STORAGE, quantity=150)
paid.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 33

> **They ask:** How do I count how long a player holds an area? He needs 10 soldiers there for 300 seconds without a break. I use AoE2ScenarioParser.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation

seconds = tm.add_variable("SECONDS").variable_id
hill = dict(area_x1=46, area_y1=26, area_x2=54, area_y2=34)

win = tm.add_trigger("Hill held", description="Hold the hill for 300 seconds.", short_description="Hill held: <SECONDS> of 300 seconds",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.variable_value(variable=seconds, comparison=Comparison.LARGER_OR_EQUAL, quantity=300)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

count = tm.add_trigger("Count", looping=True)
count.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=10, **hill)
count.new_effect.change_variable(variable=seconds, operation=Operation.ADD, quantity=1)

left = tm.add_trigger("Hill left", looping=True)
left.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=10, inverted=True, **hill)
left.new_effect.change_variable(variable=seconds, operation=Operation.SET, quantity=0)
```

Writing `<SECONDS>` in the short description shows the player the value of the variable. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 34

> **They ask:** What does the effect Modify Resource By Variable do in the scenario editor?

**Vitruvius:** `Modify Resource By Variable` changes a resource of a player by the value of a variable.

---

### 35

> **They ask:** My own victory trigger works, but the game also ends when I kill all enemies. How do I stop that?

**Vitruvius:** Under Global Victory choose `Custom` and leave its boxes empty. Then only your triggers decide. In Python:

```python
from AoE2ScenarioParser.datasets.trigger_lists import VictoryCondition

scenario.option_manager.victory_condition = VictoryCondition.CUSTOM
```

You then need a trigger for defeat as well as for victory, or the game never ends.

---

### 36

> **They ask:** The raid after 60 seconds should depend on the difficulty: 4 legionaries on Standard, 7 on Moderate, 12 on Hard. I work in the scenario editor.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

**1. "Raid STANDARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 3
- Condition: Timer: Timer 60 seconds
- Effect, 4 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60

**2. "Raid MODERATE"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 2
- Condition: Timer: Timer 60 seconds
- Effect, 7 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61

**3. "Raid HARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 1
- Condition: Timer: Timer 60 seconds
- Effect, 12 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61; 63, 61; 60, 62; 61, 62; 62, 62; 63, 62

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow.

---

### 37

> **They ask:** Hundreds of spearmen appear, one more every second! I wanted one group.
>
> **1. "Guard"** (Enabled on, Looping **on**)
> - No condition: it runs at once when it is switched on
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

**Vitruvius:** It loops and has no condition, so it is true every second. Turn `Looping` off:

**1. "Guard"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

A looping trigger needs a condition that is not always true, such as a timer.

---

### 38

> **They ask:** The raid after 120 seconds should depend on the difficulty: 2 spearmen on Standard, 4 on Moderate, 8 on Hard.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

**1. "Raid STANDARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 3
- Condition: Timer: Timer 120 seconds
- Effect, 2 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60

**2. "Raid MODERATE"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 2
- Condition: Timer: Timer 120 seconds
- Effect, 4 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60

**3. "Raid HARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 1
- Condition: Timer: Timer 120 seconds
- Effect, 8 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61; 63, 61

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow.

---

### 39

> **They ask:** do triggers run in order?

**Vitruvius:** Yes, once a second from the top of the list to the bottom, as long as the option "Run triggers and effects in display order" is on, which it is by default.

It matters as soon as two triggers touch the same variable. Clear first, then look, then count: in that order from the top.

---

### 40

> **They ask:** If I collect 500 food, it should be taken from me and I get the technology Bloodlines. I use AoE2ScenarioParser.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his food must begin again.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute

quest = tm.add_trigger("The gift", description="Gather 500 food for the king.", short_description="Gather 500 food.",
                       display_as_objective=True, display_on_screen=True)
quest.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=500)
quest.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.GAIA, tribute_list=Attribute.FOOD_STORAGE, quantity=500)
quest.new_effect.research_technology(source_player=PlayerId.ONE, technology=TechInfo.BLOODLINES.ID)
quest.new_effect.send_chat(source_player=PlayerId.ONE, message="The king thanks you and teaches your people Bloodlines.")
```

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Bloodlines, switch on `Force Technology` in the effect. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 41

> **They ask:** Which fields does `change_object_name` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Name, `new_effect.change_object_name` takes: `object_list_unit_id`, `source_player`, `string_id`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `message`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 42

> **They ask:** At the start a monk should say three sentences, one after the other: "The relic is gone." "The door was not broken." "So one of us has the key."

**Vitruvius:** Each line is a trigger of its own, 8 seconds after the one before.

**1. "Line 1"** (Enabled on, Looping off)
- Condition: Timer: Timer 3 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 7, Panel Top, Play Sound on, Message "The relic is gone."

**2. "Line 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 11 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 7, Panel Top, Play Sound on, Message "The door was not broken."

**3. "Line 3"** (Enabled on, Looping off)
- Condition: Timer: Timer 19 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 7, Panel Top, Play Sound on, Message "So one of us has the key."

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins.

---

### 43

> **They ask:** What parameters can I give `new_effect.change_object_description`?

**Vitruvius:** For the effect Change Object Description, `new_effect.change_object_description` takes: `object_list_unit_id`, `source_player`, `string_id`, `message`.

Fill in only those you need, always by name.

---

### 44

> **They ask:** new_condition.player_defeated: what are the exact parameter names?

**Vitruvius:** For the condition Player Defeated, `new_condition.player_defeated` takes: `source_player`, `inverted`.

Fill in only those you need, always by name.

---

### 45

> **They ask:** What parameters can I give `new_effect.unlock_gate`?

**Vitruvius:** For the effect Unlock Gate, `new_effect.unlock_gate` takes: `selected_object_ids`.

Fill in only those you need, always by name.

---

### 46

> **They ask:** countdown of 12 minutes, survive = win, town center gone = lose In the editor, no programming please.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

**1. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 12, Time Unit Minutes, Timer 1, Message "Hold out: <TIMER>"

**2. "Survive"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the walls for 12 minutes."
- Short Description: "Hold the walls."
- Condition: Display Timer Triggered: Timer 1
- Effect: Declare Victory: Source Player Player 1, Enabled on

**3. "Lost"** (Enabled on, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Object Town Center, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

A player without any Town Center at the start would lose in the first second. Place one before you test.

---

### 47

> **They ask:** trigger active trigger condition, what is it for

**Vitruvius:** `Trigger Active` is true while another trigger is switched on.

---

### 48

> **They ask:** What does the condition Bring Object To Object do in the scenario editor?

**Vitruvius:** `Bring Object To Object` is true when one certain unit has come to another.

---

### 49

> **They ask:** Explain the trigger condition Bring Object To Area.

**Vitruvius:** `Bring Object To Area` is true when one certain unit stands in an area. The unit must be on the map already.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=36, area_y1=36, area_x2=44, area_y2=44)
```

---

### 50

> **They ask:** enable/disable technology trigger effect, what is it for

**Vitruvius:** `Enable/Disable Technology` allows or forbids a player a technology.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.enable_disable_technology(technology=TechInfo.LOOM.ID, source_player=PlayerId.ONE, enabled=False)
```

---

### 51

> **They ask:** How do I make an objective "bring the monk to the harbour"? With 200 gold as a reward, and defeat if he dies. I use AoE2ScenarioParser.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

hero = next(u for u in scenario.unit_manager.get_player_units(PlayerId.ONE) if u.unit_const == UnitInfo.MONK.ID)

goal = tm.add_trigger("Reach the place", description="Bring the monk to the harbour.", short_description="Bring the monk to the harbour.",
                      display_as_objective=True, display_on_screen=True)
goal.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=36, area_y1=66, area_x2=44, area_y2=74)
goal.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=200)
goal.new_effect.send_chat(source_player=PlayerId.ONE, message="You have arrived. 200 gold for you.")

lost = tm.add_trigger("The monk is dead")
lost.new_condition.destroy_object(unit_object=hero.reference_id)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

`Bring Object To Area` needs one certain unit, standing on the map already. So place the monk first. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 52

> **They ask:** new_condition.own_fewer_objects: what are the exact parameter names?

**Vitruvius:** For the condition Own Fewer Objects, `new_condition.own_fewer_objects` takes: `quantity`, `object_list`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `include_changeable_weapon_objects`.

Fill in only those you need, always by name. The four `area_` fields go together.

---

### 53

> **They ask:** When do I use the condition "Technology State"?

**Vitruvius:** `Technology State` looks in which state a technology is for the player.

---

### 54

> **They ask:** What parameters can I give `new_effect.kill_object`?

**Vitruvius:** For the effect Kill Object, `new_effect.kill_object` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 55

> **They ask:** Which fields does `destroy_object` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Destroy Object, `new_condition.destroy_object` takes: `unit_object`, `inverted`.

Fill in only those you need, always by name.

---

### 56

> **They ask:** new_effect.change_civilization_name: what are the exact parameter names?

**Vitruvius:** For the effect Change Civilization Name, `new_effect.change_civilization_name` takes: `source_player`, `string_id`, `message`.

Fill in only those you need, always by name.

---

### 57

> **They ask:** Which fields does `timer` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Timer, `new_condition.timer` takes: `timer`, `inverted`.

Fill in only those you need, always by name.

---

### 58

> **They ask:** The garrison should march after 600 seconds, or earlier if 5 of my soldiers come close. I use AoE2ScenarioParser.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

alarm = tm.add_trigger("Alarm")
alarm.new_condition.timer(timer=600)
alarm.new_condition.or_()
alarm.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=25, area_y1=45, area_x2=35, area_y2=55)
alarm.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=30, location_y=50)
alarm.new_effect.send_chat(source_player=PlayerId.ONE, message="The garrison has seen you!")
```

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 59

> **They ask:** When do I use the effect "Place Foundation"?

**Vitruvius:** `Place Foundation` places the foundation of a building, which villagers must then build.

---

### 60

> **They ask:** What makes a good story for a scenario?

**Vitruvius:** One wish, one obstacle, one thing that turns out differently than one believed.

Horatius wants to save Rome; an army stands before the bridge; and he can only save it by having the bridge torn down behind his own back. That is a whole scenario, and it has three triggers that matter.

Begin with the last minute. If you know how it ends, every trigger before it knows what it is for.

---

### 61

> **They ask:** Which fields does `train_unit` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Train Unit, `new_effect.train_unit` takes: `quantity`, `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 62

> **They ask:** Explain the trigger effect Disable Object Selection.

**Vitruvius:** `Disable Object Selection` makes units that the player cannot select.

---

### 63

> **They ask:** How do I send endless waves, 4 militia each time, one every 120 seconds?

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 120, 240, 360 seconds, and so on.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 120 seconds
- Effect, 4 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 68, 68; 69, 68; 70, 68; 68, 69
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Area from 66, 66 to 72, 72, Object Type Military

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear.

---

### 64

> **They ask:** new_effect.disable_unit_attackable: what are the exact parameter names?

**Vitruvius:** For the effect Disable Unit Attackable, `new_effect.disable_unit_attackable` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 65

> **They ask:** new_effect.change_object_caption: what are the exact parameter names?

**Vitruvius:** For the effect Change Object Caption, `new_effect.change_object_caption` takes: `object_list_unit_id`, `source_player`, `string_id`, `message`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 66

> **They ask:** new_effect.task_object: what are the exact parameter names?

**Vitruvius:** For the effect Task Object, `new_effect.task_object` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `location_object_reference`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `action_type`, `selected_object_ids`, `disable_garrison_unload_sound`, `max_units_affected`, `issue_group_command`, `queue_action`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 67

> **They ask:** How can the player win over a neutral village just by walking in? I use AoE2ScenarioParser.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

join = tm.add_trigger("The village joins")
join.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=54, area_y1=14, area_x2=66, area_y2=26)
join.new_effect.change_ownership(source_player=PlayerId.THREE, target_player=PlayerId.ONE, area_x1=50, area_y1=10, area_x2=70, area_y2=30)
join.new_effect.send_chat(source_player=PlayerId.ONE, message="These people will follow you.")
```

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 68

> **They ask:** What does the effect Change Diplomacy do in the scenario editor?

**Vitruvius:** `Change Diplomacy` sets how one player stands toward another, in **one direction only**. For a true peace use it twice.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_diplomacy(source_player=PlayerId.ONE, target_player=PlayerId.TWO, diplomacy=DiplomacyState.ALLY)
```

---

### 69

> **They ask:** A village of player 3 should become mine when I reach it. With Python, please.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

join = tm.add_trigger("The village joins")
join.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=56, area_y1=16, area_x2=64, area_y2=24)
join.new_effect.change_ownership(source_player=PlayerId.THREE, target_player=PlayerId.ONE, area_x1=52, area_y1=12, area_x2=68, area_y2=28)
join.new_effect.send_chat(source_player=PlayerId.ONE, message="The elders open their doors to you.")
```

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 70

> **They ask:** At the start a centurion should say three sentences, one after the other: "The enemy is beyond the river." "We are few, and the bridge is ours." "Hold it until the sun is high."

**Vitruvius:** Each line is a trigger of its own, 6 seconds after the one before.

**1. "Line 1"** (Enabled on, Looping off)
- Condition: Timer: Timer 3 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "The enemy is beyond the river."

**2. "Line 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 9 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "We are few, and the bridge is ours."

**3. "Line 3"** (Enabled on, Looping off)
- Condition: Timer: Timer 15 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "Hold it until the sun is high."

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins.

---

### 71

> **They ask:** When player 1 walks into the valley, 10 knights should jump out at him. I work in the scenario editor.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

**1. "Ambush"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 27, 37 to 33, 43, Object Type Military
- Effect, 10 times: Create Object: Object Knight, Source Player Player 2, each on its own tile: 37, 39; 38, 39; 39, 39; 37, 40; 38, 40; 39, 40; 37, 41; 38, 41; 39, 41; 37, 42
- Effect: Attack Move: Source Player Player 2, Location 30, 40, Area from 35, 37 to 41, 43, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "Behind you!"

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky.

---

### 72

> **They ask:** When do I use the condition "Research Technology"?

**Vitruvius:** `Research Technology` is true when the player has finished a technology.

---

### 73

> **They ask:** Which fields does `set_building_gather_point` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Set Building Gather Point, `new_effect.set_building_gather_point` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 74

> **They ask:** When do I use the condition "Destroy Object"?

**Vitruvius:** `Destroy Object` is true when one certain unit or building is gone. It works only for what stands on the map at the start, for only that can be chosen.

---

### 75

> **They ask:** King of the hill: hold the hill with 1 soldier for 300 seconds and you win. If you leave, it starts again. I work in the scenario editor.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

You need the variable SECONDS.

**1. "Hill held"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the hill for 300 seconds."
- Short Description: "Hill held: <SECONDS> of 300 seconds"
- Condition: Variable Value: Quantity 300, Variable SECONDS, Comparison Larger Or Equal
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Count"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable SECONDS

**3. "Hill left"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military, Inverted on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SECONDS

Writing `<SECONDS>` in the short description shows the player the value of the variable.

---

### 76

> **They ask:** countdown of 8 minutes, survive = win, town center gone = lose I use AoE2ScenarioParser.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=8, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Hold out: <TIMER>")

win = tm.add_trigger("Survive", description="Hold the walls for 8 minutes.", short_description="Hold the walls.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.display_timer_triggered(timer_id=1)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

lost = tm.add_trigger("Lost")
lost.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

A player without any Town Center at the start would lose in the first second. Place one before you test. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 77

> **They ask:** new_effect.enable_technology_stacking: what are the exact parameter names?

**Vitruvius:** For the effect Enable Technology Stacking, `new_effect.enable_technology_stacking` takes: `source_player`, `technology`, `quantity`.

Fill in only those you need, always by name.

---

### 78

> **They ask:** Explain the trigger effect Set Building Gather Point.

**Vitruvius:** `Set Building Gather Point` sets the gathering point of buildings.

---

### 79

> **They ask:** Ambush please: 5 legionaries appear when my soldiers come near a certain place. Only once. I work in the scenario editor.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

**1. "Ambush"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 47, 37 to 53, 43, Object Type Military
- Effect, 5 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 57, 39; 58, 39; 59, 39; 57, 40; 58, 40
- Effect: Attack Move: Source Player Player 2, Location 50, 40, Area from 55, 37 to 61, 43, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "It was too quiet here."

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky.

---

### 80

> **They ask:** Once a minute the player gets a new soldier if he has none. But when his last one falls after two minutes, the new one comes at once, not at the end of the minute.
>
> **1. "Levy"** (Enabled on, Looping **on**)
> - Condition: Timer: Timer 60 seconds
> - Condition: Own Fewer Objects: Quantity 0, Source Player Player 1, Object Type Military
> - Effect: Create Object: Object Spearman, Source Player Player 1, Location 40, 40

**Vitruvius:** The timer begins anew only when the **whole** trigger has run. As long as he had soldiers it did not run, so its minute was over long ago and waited for the other condition. Make a clock of its own. Every minute it wakes the levy, and "Close" below puts the levy to sleep again in the same second:

**1. "Clock"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Effect: Activate Trigger: Trigger "Levy"
- Effect: Activate Trigger: Trigger "Close"

**2. "Levy"** (Enabled **off**, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 1, Object Type Military
- Effect: Create Object: Object Spearman, Source Player Player 1, Location 40, 40

**3. "Close"** (Enabled **off**, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Deactivate Trigger: Trigger "Levy"

The order matters: first "Clock", then "Levy", then "Close". So the levy looks exactly once a minute.

---

### 81

> **They ask:** Which fields does `own_objects` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Own Objects, `new_condition.own_objects` takes: `quantity`, `object_list`, `source_player`, `object_group`, `object_type`, `include_changeable_weapon_objects`.

Fill in only those you need, always by name.

---

### 82

> **They ask:** object visible multiplayer trigger condition, what is it for

**Vitruvius:** `Object Visible Multiplayer` is true while a certain player can see this unit.

---

### 83

> **They ask:** When player 1 walks into the valley, 8 militia should jump out at him. I work in the scenario editor.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

**1. "Ambush"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 37, 47 to 43, 53, Object Type Military
- Effect, 8 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 47, 49; 48, 49; 49, 49; 47, 50; 48, 50; 49, 50; 47, 51; 48, 51
- Effect: Attack Move: Source Player Player 2, Location 40, 50, Area from 45, 47 to 51, 53, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "Behind you!"

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky.

---

### 84

> **They ask:** Should I use `object_visible` in my scenario?

**Vitruvius:** No, it is outdated. It does not work reliably, not even for one player. Take `object_visible_multiplayer` instead.

---

### 85

> **They ask:** Which fields does `clear_timer` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Clear Timer, `new_effect.clear_timer` takes: `timer`.

Fill in only those you need, always by name.

---

### 86

> **They ask:** Mission: raze the dock in 10 minutes or lose. Which triggers? Write it in Python.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

target = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.DOCK.ID)

win = tm.add_trigger("Raze it", description="Destroy the dock within 10 minutes.", short_description="Destroy the dock.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.destroy_object(unit_object=target.reference_id)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=10, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Time left: <TIMER>")

late = tm.add_trigger("Too late")
late.new_condition.timer(timer=600)
late.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 10 minutes, 600 seconds. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

[Next page](scenario_v1_02.md)
