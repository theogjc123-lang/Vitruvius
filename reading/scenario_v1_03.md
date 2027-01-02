# scenario_v1, page 3 of 5

### 175

> **They ask:** Every 45 seconds 4 long swordsmen of player 2 should attack. Write it in Python.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 45, 90, 135 seconds, and so on.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
for i in range(4):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.LONG_SWORDSMAN.ID, source_player=PlayerId.TWO, location_x=10 + i % 3, location_y=40 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                            location_x=40, location_y=40, area_x1=8, area_y1=38, area_x2=14, area_y2=44)
```

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 176

> **They ask:** How do I make a short dialogue at the beginning? A scout cavalry speaks three lines. Write it in Python.

**Vitruvius:** Each line is a trigger of its own, 10 seconds after the one before.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import PanelLocation
from AoE2ScenarioParser.datasets.units import UnitInfo

lines = [
    "I have seen their fires, sir.",
    "More than I could count.",
    "They will be here by dawn.",
]
for number, text in enumerate(lines):
    say = tm.add_trigger(f"Line {number + 1}")
    say.new_condition.timer(timer=3 + number * 10)
    say.new_effect.display_instructions(object_list_unit_id=UnitInfo.SCOUT_CAVALRY.ID, source_player=PlayerId.ONE, display_time=9,
                                        instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)
```

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 177

> **They ask:** Which fields does `object_hp` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Object HP, `new_condition.object_hp` takes: `quantity`, `unit_object`, `inverted`, `comparison`.

Fill in only those you need, always by name.

---

### 178

> **They ask:** What parameters can I give `new_condition.building_is_trading`?

**Vitruvius:** For the condition Building Is Trading, `new_condition.building_is_trading` takes: `unit_object`, `inverted`.

Fill in only those you need, always by name.

---

### 179

> **They ask:** What does the condition Building Is Trading do in the scenario editor?

**Vitruvius:** `Building Is Trading` is true while someone trades with this building.

---

### 180

> **They ask:** How do I make a short dialogue at the beginning? A king speaks three lines. With Python, please.

**Vitruvius:** Each line is a trigger of its own, 8 seconds after the one before.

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
    say.new_condition.timer(timer=3 + number * 8)
    say.new_effect.display_instructions(object_list_unit_id=UnitInfo.KING.ID, source_player=PlayerId.ONE, display_time=7,
                                        instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)
```

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 181

> **They ask:** I set player 1 to ally with player 2, but his soldiers still attack me.
>
> **1. "Peace"** (Enabled on, Looping off)
> - Condition: Timer: Timer 10 seconds
> - Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 1, Target Player Player 2

**Vitruvius:** Friendship has two directions, and the effect sets only one. You love him; he does not yet love you. Add the other:

**1. "Peace"** (Enabled on, Looping off)
- Condition: Timer: Timer 10 seconds
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 1, Target Player Player 2
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 1

The same holds for war.

---

### 182

> **They ask:** Explain the trigger condition Object Selected Multiplayer.

**Vitruvius:** `Object Selected Multiplayer` is true while a certain player has this unit selected.

---

### 183

> **They ask:** What parameters can I give `new_effect.modify_variable_by_resource`?

**Vitruvius:** For the effect Modify Variable By Resource, `new_effect.modify_variable_by_resource` takes: `tribute_list`, `source_player`, `operation`, `variable`.

Fill in only those you need, always by name.

---

### 184

> **They ask:** What parameters can I give `new_condition.object_attacked`?

**Vitruvius:** For the condition Object Attacked, `new_condition.object_attacked` takes: `object_list`, `quantity`, `source_player`, `object_group`, `object_type`, `unit_object`, `inverted`.

Fill in only those you need, always by name.

---

### 185

> **They ask:** change ownership trigger effect, what is it for

**Vitruvius:** `Change Ownership` gives units of one player to another. Without an area it gives all of them on the map.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_ownership(source_player=PlayerId.THREE, target_player=PlayerId.ONE, area_x1=10, area_y1=10, area_x2=20, area_y2=20)
```

---

### 186

> **They ask:** I want a survival mission: whoever still has his Town Center after 5 minutes wins. With a countdown on the screen.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

**1. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 5, Time Unit Minutes, Timer 1, Message "Hold out: <TIMER>"

**2. "Survive"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the walls for 5 minutes."
- Short Description: "Hold the walls."
- Condition: Display Timer Triggered: Timer 1
- Effect: Declare Victory: Source Player Player 1, Enabled on

**3. "Lost"** (Enabled on, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Object Town Center, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

A player without any Town Center at the start would lose in the first second. Place one before you test.

---

### 187

> **They ask:** Day and night in my scenario: 300 seconds of light, 150 seconds of dark, forever.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

**1. "Dusk"** (Enabled on, Looping off)
- Condition: Timer: Timer 300 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Night
- Effect: Activate Trigger: Trigger "Dawn"

**2. "Dawn"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 150 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Default
- Effect: Activate Trigger: Trigger "Dusk"

A timer counts from the moment when its trigger is switched on. That is what makes this simple.

---

### 188

> **They ask:** What does the condition Variable Value do in the scenario editor?

**Vitruvius:** `Variable Value` compares a variable with a number.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.variable_value(variable=score.variable_id, comparison=Comparison.LARGER_OR_EQUAL, quantity=10)
```

---

### 189

> **They ask:** What is the difference between Kill Object and Remove Object?

**Vitruvius:** `Kill Object` lets them fall as in battle. `Remove Object` makes them vanish, without a death. Use the first when the player should see it, the second for what must be tidied away, such as markers or an army that has "marched off".

---

### 190

> **They ask:** A gate should open only if the player pays 150 gold. He should be asked first.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

**1. "Shut"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Lock Gate: Units your Gate North To South

**2. "Ask"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 33, 37 to 39, 43, Object Type Military
- Condition: Accumulate Attribute: Quantity 150, Resource Gold, Source Player Player 1
- Effect: Create Decision: Decision ID 1, Message "The gate opens for 150 gold.", Option 1 "Pay", Option 2 "Turn back"

**3. "Paid"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Tribute: Quantity 150, Resource Gold, Source Player Player 1, Target Player Player 2
- Effect: Unlock Gate: Units your Gate North To South

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more.

---

### 191

> **They ask:** Explain the trigger effect Replace Object.

**Vitruvius:** `Replace Object` turns units into another kind, and may give them to another player.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.replace_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.ONE, target_player=PlayerId.ONE, object_list_unit_id_2=UnitInfo.CROSSBOWMAN.ID)
```

---

### 192

> **They ask:** What does the effect Clear Instructions do in the scenario editor?

**Vitruvius:** `Clear Instructions` empties a panel before its time is over.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.clear_instructions(instruction_panel_position=PanelLocation.TOP)
```

---

### 193

> **They ask:** Of my two messages only the second is shown.
>
> **1. "Talk"** (Enabled on, Looping off)
> - No condition: it runs at once when it is switched on
> - Effect: Display Instructions: Source Player Player 1, Display Time 10, Panel Top, Play Sound off, Message "They are coming."
> - Effect: Display Instructions: Source Player Player 1, Display Time 10, Panel Top, Play Sound off, Message "Close the gates!"

**Vitruvius:** Both go to the top panel in the same second, and a panel shows one text at a time. Give the second a trigger of its own, a little later:

**1. "Talk"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Instructions: Source Player Player 1, Display Time 10, Panel Top, Play Sound off, Message "They are coming."

**2. "Talk 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 11 seconds
- Effect: Display Instructions: Source Player Player 1, Display Time 10, Panel Top, Play Sound off, Message "Close the gates!"

Or put one of them at the bottom, if both should be seen together.

---

### 194

> **They ask:** A gate should open only if the player pays 200 food. He should be asked first. Write it in Python.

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
ask.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=200)
ask.new_effect.create_decision(decision_id=1, message="The gate opens for 200 food.", message_option1="Pay", message_option2="Turn back")

paid = tm.add_trigger("Paid")
paid.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
paid.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.FOOD_STORAGE, quantity=200)
paid.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 195

> **They ask:** countdown of 20 minutes, survive = win, town center gone = lose With Python, please.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=20, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Hold out: <TIMER>")

win = tm.add_trigger("Survive", description="Hold the walls for 20 minutes.", short_description="Hold the walls.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.display_timer_triggered(timer_id=1)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

lost = tm.add_trigger("Lost")
lost.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

A player without any Town Center at the start would lose in the first second. Place one before you test. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 196

> **They ask:** When player 1 walks into the valley, 6 militia should jump out at him.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

**1. "Ambush"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 27, 37 to 33, 43, Object Type Military
- Effect, 6 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 37, 39; 38, 39; 39, 39; 37, 40; 38, 40; 39, 40
- Effect: Attack Move: Source Player Player 2, Location 30, 40, Area from 35, 37 to 41, 43, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "It was too quiet here."

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky.

---

### 197

> **They ask:** The garrison should march after 480 seconds, or earlier if 5 of my soldiers come close.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

**1. "Alarm"** (Enabled on, Looping off)
- Condition: Timer: Timer 480 seconds
- Condition: Or
- Condition: Objects In Area: Quantity 5, Source Player Player 1, Area from 25, 45 to 35, 55, Object Type Military
- Effect: Attack Move: Source Player Player 2, Location 30, 50, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "The garrison has seen you!"

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C.

---

### 198

> **They ask:** What does the effect Change Color Mood do in the scenario editor?

**Vitruvius:** `Change Color Mood` changes the light of the whole map, for example to night. The number is how many seconds the change takes.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_color_mood(color_mood=ColorMood.NIGHT, quantity=8)
```

---

### 199

> **They ask:** When player 1 walks into the valley, 5 cavalry archers should jump out at him.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

**1. "Ambush"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 37, 47 to 43, 53, Object Type Military
- Effect, 5 times: Create Object: Object Cavalry Archer, Source Player Player 2, each on its own tile: 47, 49; 48, 49; 49, 49; 47, 50; 48, 50
- Effect: Attack Move: Source Player Player 2, Location 40, 50, Area from 45, 47 to 51, 53, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "To arms! This road was a trap."

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky.

---

### 200

> **They ask:** How can my scenario be harder on Hard? I want 4, 7 or 12 archers after 60 seconds. In the editor, no programming please.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

**1. "Raid STANDARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 3
- Condition: Timer: Timer 60 seconds
- Effect, 4 times: Create Object: Object Archer, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60

**2. "Raid MODERATE"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 2
- Condition: Timer: Timer 60 seconds
- Effect, 7 times: Create Object: Object Archer, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61

**3. "Raid HARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 1
- Condition: Timer: Timer 60 seconds
- Effect, 12 times: Create Object: Object Archer, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61; 63, 61; 60, 62; 61, 62; 62, 62; 63, 62

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow.

---

### 201

> **They ask:** I need enemy waves: militia, 3 at a time, 45 sec between them In the editor, no programming please.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 45, 90, 135 seconds, and so on.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 45 seconds
- Effect, 3 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 40, 10; 41, 10; 42, 10
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Area from 38, 8 to 44, 14, Object Type Military

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear.

---

### 202

> **They ask:** What does the effect Change Object Player Name do in the scenario editor?

**Vitruvius:** `Change Object Player Name` changes the player name that is shown for units.

---

### 203

> **They ask:** new_effect.acknowledge_multiplayer_ai_signal: what are the exact parameter names?

**Vitruvius:** For the effect Acknowledge Multiplayer AI Signal, `new_effect.acknowledge_multiplayer_ai_signal` takes: `ai_signal_value`.

Fill in only those you need, always by name.

---

### 204

> **They ask:** What does the effect Remove Object do in the scenario editor?

**Vitruvius:** `Remove Object` takes units off the map at once, without dying.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.remove_object(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, area_x1=36, area_y1=36, area_x2=44, area_y2=44)
```

---

### 205

> **They ask:** When does a looping trigger run again?

**Vitruvius:** Every second in which all its conditions are true. If it has a timer, the timer begins anew after each run, so a timer of 60 makes it run once a minute.

A trigger that does not loop runs once and then switches itself off. Another trigger can switch it on again with `Activate Trigger`.

---

### 206

> **They ask:** Day and night in my scenario: 180 seconds of light, 90 seconds of dark, forever.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

**1. "Dusk"** (Enabled on, Looping off)
- Condition: Timer: Timer 180 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Twilight
- Effect: Activate Trigger: Trigger "Dawn"

**2. "Dawn"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 90 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Default
- Effect: Activate Trigger: Trigger "Dusk"

A timer counts from the moment when its trigger is switched on. That is what makes this simple.

---

### 207

> **They ask:** new_condition.victory_timer: what are the exact parameter names?

**Vitruvius:** For the condition Victory Timer, `new_condition.victory_timer` takes: `quantity`, `source_player`, `inverted`, `comparison`, `victory_timer_type`.

Fill in only those you need, always by name.

---

### 208

> **They ask:** When do I use the effect "Create Garrisoned Object"?

**Vitruvius:** `Create Garrisoned Object` puts a new unit inside others, which must be able to hold units.

---

### 209

> **They ask:** researching tech trigger condition, what is it for

**Vitruvius:** `Researching Tech` is true while a technology is being researched, and no longer when it is done.

---

### 210

> **They ask:** What does the effect Change Object Caption do in the scenario editor?

**Vitruvius:** `Change Object Caption` changes the text that hovers above units.

---

### 211

> **They ask:** A gate should open only if the player pays 500 gold. He should be asked first.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

**1. "Shut"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Lock Gate: Units your Gate North To South

**2. "Ask"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 33, 37 to 39, 43, Object Type Military
- Condition: Accumulate Attribute: Quantity 500, Resource Gold, Source Player Player 1
- Effect: Create Decision: Decision ID 1, Message "The gate opens for 500 gold.", Option 1 "Pay", Option 2 "Turn back"

**3. "Paid"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Tribute: Quantity 500, Resource Gold, Source Player Player 1, Target Player Player 2
- Effect: Unlock Gate: Units your Gate North To South

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more.

---

### 212

> **They ask:** The player has to bring his scout to the harbour and gets 300 gold for it. If the scout dies, he loses.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

**1. "Reach the place"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Bring the scout to the harbour."
- Short Description: "Bring the scout to the harbour."
- Condition: Bring Object To Area: Unit your Scout Cavalry, Area from 7, 37 to 13, 43
- Effect: Modify Resource: Quantity 300, Resource Gold, Source Player Player 1, Operation Add
- Effect: Send Chat: Source Player Player 1, Message "You have arrived. 300 gold for you."

**2. "The scout is dead"** (Enabled on, Looping off)
- Condition: Destroy Object: Unit your Scout Cavalry
- Effect: Declare Victory: Source Player Player 1, Enabled off

`Bring Object To Area` needs one certain unit, standing on the map already. So place the scout first.

---

### 213

> **They ask:** Ambush please: 5 militia appear when my soldiers come near a certain place. Only once. I use AoE2ScenarioParser.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

trap = tm.add_trigger("Ambush")
trap.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=47, area_y1=37, area_x2=53, area_y2=43)
for i in range(5):
    trap.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.TWO, location_x=57 + i % 3, location_y=39 + i // 3)
trap.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=50, location_y=40,
                            area_x1=55, area_y1=37, area_x2=61, area_y2=43)
trap.new_effect.send_chat(source_player=PlayerId.ONE, message="To arms! This road was a trap.")
```

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 214

> **They ask:** When do I use the condition "Object Has Target"?

**Vitruvius:** `Object Has Target` is true when one unit has another, or one of a kind, as its target.

---

### 215

> **They ask:** How do I make the map dark after 240 seconds and bright again 120 seconds later, over and over? With Python, please.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

```python
from AoE2ScenarioParser.datasets.trigger_lists import ColorMood

dusk = tm.add_trigger("Dusk")
dawn = tm.add_trigger("Dawn", enabled=False)

dusk.new_condition.timer(timer=240)
dusk.new_effect.change_color_mood(color_mood=ColorMood.NIGHT, quantity=8)
dusk.new_effect.activate_trigger(trigger_id=dawn.trigger_id)

dawn.new_condition.timer(timer=120)
dawn.new_effect.change_color_mood(color_mood=ColorMood.DEFAULT, quantity=8)
dawn.new_effect.activate_trigger(trigger_id=dusk.trigger_id)
```

A timer counts from the moment when its trigger is switched on. That is what makes this simple. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 216

> **They ask:** How do I give a losing player reinforcements? 6 woad raiders when he is down to 8 soldiers, after 60 seconds at the earliest. Write it in Python.

**Vitruvius:** `Own Fewer Objects` means "at most": with 8, it is true at 8 soldiers as well as at none.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

relief = tm.add_trigger("Relief")
relief.new_condition.timer(timer=60)
relief.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=8)
for i in range(6):
    relief.new_effect.create_object(object_list_unit_id=UnitInfo.WOAD_RAIDER.ID, source_player=PlayerId.ONE, location_x=40 + i % 3, location_y=70 + i // 3)
relief.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=70, scroll=True, quantity=2)
relief.new_effect.send_chat(source_player=PlayerId.ONE, message="Help has come!")
```

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 217

> **They ask:** objects in area trigger condition, what is it for

**Vitruvius:** `Objects In Area` is true when the player has at least so many objects in an area.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=36, area_y1=36, area_x2=44, area_y2=44)
```

---

### 218

> **They ask:** When do I use the effect "Modify Variable By Resource"?

**Vitruvius:** `Modify Variable By Resource` changes a variable by what a player has of a resource.

---

### 219

> **They ask:** A gate should open only if the player pays 500 wood. He should be asked first. I use AoE2ScenarioParser.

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
ask.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.WOOD_STORAGE, quantity=500)
ask.new_effect.create_decision(decision_id=1, message="The gate opens for 500 wood.", message_option1="Pay", message_option2="Turn back")

paid = tm.add_trigger("Paid")
paid.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
paid.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.WOOD_STORAGE, quantity=500)
paid.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 220

> **They ask:** A gate should open only if the player pays 100 wood. He should be asked first. In the editor, no programming please.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

**1. "Shut"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Lock Gate: Units your Gate North To South

**2. "Ask"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 33, 37 to 39, 43, Object Type Military
- Condition: Accumulate Attribute: Quantity 100, Resource Wood, Source Player Player 1
- Effect: Create Decision: Decision ID 1, Message "The gate opens for 100 wood.", Option 1 "Pay", Option 2 "Turn back"

**3. "Paid"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Tribute: Quantity 100, Resource Wood, Source Player Player 1, Target Player Player 2
- Effect: Unlock Gate: Units your Gate North To South

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more.

---

### 221

> **They ask:** The wave comes once and then never again.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> wave = tm.add_trigger("Wave")
> wave.new_condition.timer(timer=60)
> wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
> ```

**Vitruvius:** The trigger does not loop. After its work it switches itself off. Turn `Looping` on:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=60)
wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
```

The timer then begins anew each time.

---

### 222

> **They ask:** How do I find out why my trigger does not fire?

**Vitruvius:** Let it speak. Add `Send Chat` with its own name as the message, and test:

1. The line appears: the trigger runs, and the fault is in its effects. Look at the area and the player.
2. It does not appear: take its conditions out one by one until it does. The last one you took out is the culprit.
3. Still nothing: is the trigger switched on at all?

Give each trigger another sentence, for the same line twice is shown only once.

---

### 223

> **They ask:** The player has to bring his king to the camp and gets 100 gold for it. If the king dies, he loses. In the editor, no programming please.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

**1. "Reach the place"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Bring the king to the camp."
- Short Description: "Bring the king to the camp."
- Condition: Bring Object To Area: Unit your King, Area from 9, 9 to 15, 15
- Effect: Modify Resource: Quantity 100, Resource Gold, Source Player Player 1, Operation Add
- Effect: Send Chat: Source Player Player 1, Message "You have arrived. 100 gold for you."

**2. "The king is dead"** (Enabled on, Looping off)
- Condition: Destroy Object: Unit your King
- Effect: Declare Victory: Source Player Player 1, Enabled off

`Bring Object To Area` needs one certain unit, standing on the map already. So place the king first.

---

### 224

> **They ask:** What parameters can I give `new_condition.accumulate_attribute`?

**Vitruvius:** For the condition Accumulate Attribute, `new_condition.accumulate_attribute` takes: `quantity`, `attribute`, `source_player`, `inverted`.

Fill in only those you need, always by name.

---

### 225

> **They ask:** The player gets 100 gold for reaching the tower. He gets it every second and is rich in no time!
>
> **1. "Prize"** (Enabled on, Looping **on**)
> - Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 38, 38 to 42, 42
> - Effect: Modify Resource: Quantity 100, Resource Gold, Source Player Player 1, Operation Add

**Vitruvius:** He stands there longer than a second, and a looping trigger pays again each time. Turn `Looping` off, then it pays once:

**1. "Prize"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 38, 38 to 42, 42
- Effect: Modify Resource: Quantity 100, Resource Gold, Source Player Player 1, Operation Add

If you want an income for holding the tower, leave it on and add a `Timer` of 30 seconds.

---

### 226

> **They ask:** When do I use the effect "Script Call"?

**Vitruvius:** `Script Call` calls an XS function. It may also hold the function itself.

---

### 227

> **They ask:** When do I use the effect "Modify Attribute"?

**Vitruvius:** `Modify Attribute` changes a property of a whole **kind** of unit of a player, such as its range or hit points.

---

### 228

> **They ask:** What parameters can I give `new_effect.script_call`?

**Vitruvius:** For the effect Script Call, `new_effect.script_call` takes: `string_id`, `message`.

Fill in only those you need, always by name.

---

### 229

> **They ask:** When do I use the effect "Modify Object Attribute"?

**Vitruvius:** `Modify Object Attribute` changes a property of certain units only, not of the whole kind.

---

### 230

> **They ask:** Mission: raze the castle in 20 minutes or lose. Which triggers? I use AoE2ScenarioParser.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

target = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.CASTLE.ID)

win = tm.add_trigger("Raze it", description="Destroy the castle within 20 minutes.", short_description="Destroy the castle.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.destroy_object(unit_object=target.reference_id)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=20, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Time left: <TIMER>")

late = tm.add_trigger("Too late")
late.new_condition.timer(timer=1200)
late.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 20 minutes, 1200 seconds. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 231

> **They ask:** Which fields does `change_object_player_name` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Player Name, `new_effect.change_object_player_name` takes: `object_list_unit_id`, `source_player`, `string_id`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `message`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 232

> **They ask:** When do I use the condition "Object HP"?

**Vitruvius:** `Object HP` compares the hit points of one unit with a number.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.object_hp(unit_object=hero.reference_id, comparison=Comparison.LESS, quantity=30)
```

---

### 233

> **They ask:** new_effect.modify_attribute: what are the exact parameter names?

**Vitruvius:** For the effect Modify Attribute, `new_effect.modify_attribute` takes: `quantity`, `armour_attack_quantity`, `armour_attack_class`, `object_list_unit_id`, `source_player`, `operation`, `object_attributes`, `message`.

Fill in only those you need, always by name.

---

### 234

> **They ask:** If the player has 5 soldiers or fewer, 5 militia should come to help him, but only once and not in the first 120 seconds. I work in the scenario editor.

**Vitruvius:** `Own Fewer Objects` means "at most": with 5, it is true at 5 soldiers as well as at none.

**1. "Relief"** (Enabled on, Looping off)
- Condition: Timer: Timer 120 seconds
- Condition: Own Fewer Objects: Quantity 5, Source Player Player 1, Object Type Military
- Effect, 5 times: Create Object: Object Militia, Source Player Player 1, each on its own tile: 40, 10; 41, 10; 42, 10; 40, 11; 41, 11
- Effect: Change View: Quantity 2, Source Player Player 1, Location 40, 10
- Effect: Send Chat: Source Player Player 1, Message "Help has come!"

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once.

---

### 235

> **They ask:** When do I use the effect "Change Technology Cost"?

**Vitruvius:** `Change Technology Cost` changes what a technology costs. Two bugs to know: it works for **all** players, and each cost must first be set to -1.

---

### 236

> **They ask:** modify variable by variable trigger effect, what is it for

**Vitruvius:** `Modify Variable By Variable` reckons with two variables and keeps the result in the first.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.modify_variable_by_variable(variable=score.variable_id, operation=Operation.ADD, variable2=other.variable_id)
```

---

### 237

> **They ask:** I want to change the price of knights with a trigger but it does strange things.

**Vitruvius:** There is a bug to walk around. First set every cost of the knight to -1, which empties them, and only then the new price, each with its own `Change Object Cost` effect, in this order, in the same trigger. Two kinds of resources are the most a unit can cost.

For technologies it is worse: `Change Technology Cost` changes the price for **all** players.

---

### 238

> **They ask:** Which fields does `capture_object` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Capture Object, `new_condition.capture_object` takes: `unit_object`, `source_player`, `inverted`.

Fill in only those you need, always by name.

---

### 239

> **They ask:** The gate should open when the key bearer OR the king is there. It opens only if both are there.
>
> ```python
> from AoE2ScenarioParser.datasets.buildings import BuildingInfo
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> gate = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.GATE_NORTH_TO_SOUTH.ID)
>
> opened = tm.add_trigger("Open")
> opened.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=34, area_y2=34)
> opened.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=34, area_y2=34)
> opened.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
> ```

**Vitruvius:** Conditions in one trigger must all be true. Put an `Or` between the two:

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

gate = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.GATE_NORTH_TO_SOUTH.ID)

opened = tm.add_trigger("Open")
opened.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.MONK.ID, quantity=1, area_x1=30, area_y1=30, area_x2=34, area_y2=34)
opened.new_condition.or_()
opened.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.KING.ID, quantity=1, area_x1=30, area_y1=30, area_x2=34, area_y2=34)
opened.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

It joins only the condition above it and the one below.

---

### 240

> **They ask:** What parameters can I give `new_effect.heal_object`?

**Vitruvius:** For the effect Heal Object, `new_effect.heal_object` takes: `quantity`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 241

> **They ask:** Display Order of objectives, is 1 at the top or at the bottom?

**Vitruvius:** The highest number stands at the top; they are shown in descending order. Give the heading 100, the main task 50 and the side tasks less, and leave gaps, so that you can put something between them later.

---

### 242

> **They ask:** Which fields does `unload` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Unload, `new_effect.unload` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `location_object_reference`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 243

> **They ask:** Which fields does `change_technology_cost` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Technology Cost, `new_effect.change_technology_cost` takes: `source_player`, `technology`, `resource_1`, `resource_1_quantity`, `resource_2`, `resource_2_quantity`, `resource_3`, `resource_3_quantity`.

Fill in only those you need, always by name.

---

### 244

> **They ask:** How do I make an objective "bring the trade cart to the bridge"? With 100 gold as a reward, and defeat if he dies.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

**1. "Reach the place"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Bring the trade cart to the bridge."
- Short Description: "Bring the trade cart to the bridge."
- Condition: Bring Object To Area: Unit your Trade Cart Empty, Area from 66, 66 to 70, 70
- Effect: Modify Resource: Quantity 100, Resource Gold, Source Player Player 1, Operation Add
- Effect: Send Chat: Source Player Player 1, Message "You have arrived. 100 gold for you."

**2. "The trade cart is dead"** (Enabled on, Looping off)
- Condition: Destroy Object: Unit your Trade Cart Empty
- Effect: Declare Victory: Source Player Player 1, Enabled off

`Bring Object To Area` needs one certain unit, standing on the map already. So place the trade cart first.

---

### 245

> **They ask:** How can the player win over a neutral village just by walking in?

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

**1. "The village joins"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 14, 14 to 26, 26
- Effect: Change Ownership: Source Player Player 3, Target Player Player 1, Area from 10, 10 to 30, 30
- Effect: Send Chat: Source Player Player 1, Message "The elders open their doors to you."

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his.

---

### 246

> **They ask:** display timer triggered trigger condition, what is it for

**Vitruvius:** `Display Timer Triggered` is true when a clock shown by `Display Timer` has run out.

---

### 247

> **They ask:** countdown of 15 minutes, survive = win, town center gone = lose

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

**1. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 15, Time Unit Minutes, Timer 1, Message "Hold out: <TIMER>"

**2. "Survive"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the city for 15 minutes."
- Short Description: "Hold the city."
- Condition: Display Timer Triggered: Timer 1
- Effect: Declare Victory: Source Player Player 1, Enabled on

**3. "Lost"** (Enabled on, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Object Town Center, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

A player without any Town Center at the start would lose in the first second. Place one before you test.

---

### 248

> **They ask:** Mission: raze the tower in 20 minutes or lose. Which triggers? Write it in Python.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

target = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.WATCH_TOWER.ID)

win = tm.add_trigger("Raze it", description="Destroy the tower within 20 minutes.", short_description="Destroy the tower.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.destroy_object(unit_object=target.reference_id)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=20, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Time left: <TIMER>")

late = tm.add_trigger("Too late")
late.new_condition.timer(timer=1200)
late.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 20 minutes, 1200 seconds. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 249

> **They ask:** Which fields does `change_object_armor` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Armor, `new_effect.change_object_armor` takes: `armour_attack_quantity`, `armour_attack_class`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `operation`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 250

> **They ask:** What does the condition Own Fewer Objects do in the scenario editor?

**Vitruvius:** `Own Fewer Objects` is true when the player has **at most** so many objects. With 0 it means "none left".

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
```

---

### 251

> **They ask:** How can the player win over a neutral village just by walking in? I work in the scenario editor.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

**1. "The village joins"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 55, 55 to 65, 65
- Effect: Change Ownership: Source Player Player 3, Target Player Player 1, Area from 51, 51 to 69, 69
- Effect: Send Chat: Source Player Player 1, Message "The village joins you."

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his.

---

### 252

> **They ask:** Which fields does `decision_triggered` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Decision Triggered, `new_condition.decision_triggered` takes: `inverted`, `decision_id`, `decision_option`.

Fill in only those you need, always by name.

---

### 253

> **They ask:** How do I make a toll gate? 100 gold, with a yes/no question. I work in the scenario editor.

**Vitruvius:** The gate is locked at the start. When soldiers stand before it and the purse is full enough, the question appears; only "Pay" takes the toll and opens the gate.

**1. "Shut"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Lock Gate: Units your Gate North To South

**2. "Ask"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 33, 37 to 39, 43, Object Type Military
- Condition: Accumulate Attribute: Quantity 100, Resource Gold, Source Player Player 1
- Effect: Create Decision: Decision ID 1, Message "The gate opens for 100 gold.", Option 1 "Pay", Option 2 "Turn back"

**3. "Paid"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Tribute: Quantity 100, Resource Gold, Source Player Player 1, Target Player Player 2
- Effect: Unlock Gate: Units your Gate North To South

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more.

---

### 254

> **They ask:** Ambush please: 8 knights appear when my soldiers come near a certain place. Only once. I use AoE2ScenarioParser.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

trap = tm.add_trigger("Ambush")
trap.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=27, area_y1=37, area_x2=33, area_y2=43)
for i in range(8):
    trap.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=37 + i % 3, location_y=39 + i // 3)
trap.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=30, location_y=40,
                            area_x1=35, area_y1=37, area_x2=41, area_y2=43)
trap.new_effect.send_chat(source_player=PlayerId.ONE, message="They were waiting for us!")
```

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 255

> **They ask:** How can the player win over a neutral village just by walking in? Write it in Python.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

```python
from AoE2ScenarioParser.datasets.players import PlayerId

join = tm.add_trigger("The village joins")
join.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=16, area_y1=56, area_x2=24, area_y2=64)
join.new_effect.change_ownership(source_player=PlayerId.THREE, target_player=PlayerId.ONE, area_x1=12, area_y1=52, area_x2=28, area_y2=68)
join.new_effect.send_chat(source_player=PlayerId.ONE, message="These people will follow you.")
```

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 256

> **They ask:** A village of player 3 should become mine when I reach it. I work in the scenario editor.

**Vitruvius:** One condition, one effect: whoever of player 1 stands in the village turns everything of player 3 in the area into his own.

**1. "The village joins"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 55, 15 to 65, 25
- Effect: Change Ownership: Source Player Player 3, Target Player Player 1, Area from 51, 11 to 69, 29
- Effect: Send Chat: Source Player Player 1, Message "The elders open their doors to you."

The area of the effect is larger than that of the condition, so that no house at the edge is forgotten. What player 3 owns elsewhere stays his.

---

### 257

> **They ask:** Of my two messages only the second is shown.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import PanelLocation
>
> talk = tm.add_trigger("Talk")
> talk.new_effect.display_instructions(source_player=PlayerId.ONE, display_time=10, instruction_panel_position=PanelLocation.TOP, message="They are coming.")
> talk.new_effect.display_instructions(source_player=PlayerId.ONE, display_time=10, instruction_panel_position=PanelLocation.TOP, message="Close the gates!")
> ```

**Vitruvius:** Both go to the top panel in the same second, and a panel shows one text at a time. Give the second a trigger of its own, a little later:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import PanelLocation

talk = tm.add_trigger("Talk")
talk.new_effect.display_instructions(source_player=PlayerId.ONE, display_time=10, instruction_panel_position=PanelLocation.TOP, message="They are coming.")

talk = tm.add_trigger("Talk 2")
talk.new_condition.timer(timer=11)
talk.new_effect.display_instructions(source_player=PlayerId.ONE, display_time=10, instruction_panel_position=PanelLocation.TOP, message="Close the gates!")
```

Or put one of them at the bottom, if both should be seen together.

---

### 258

> **They ask:** My scenario is won in the very first second. Why?
>
> **1. "Win"** (Enabled on, Looping off)
> - Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
> - Effect: Declare Victory: Source Player Player 1, Enabled on
>
> **2. "Raid"** (Enabled on, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

**Vitruvius:** Before the raid comes, the enemy has no soldiers either, and that is all your victory asks. Let it wait until the raid is there:

**1. "Win"** (Enabled on, Looping off)
- Condition: Timer: Timer 61 seconds
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Raid"** (Enabled on, Looping off)
- Condition: Timer: Timer 60 seconds
- Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

A trigger does not know what you mean to do later. It sees only this second.

---

### 259

> **They ask:** What parameters can I give `new_condition.trigger_active`?

**Vitruvius:** For the condition Trigger Active, `new_condition.trigger_active` takes: `trigger_id`, `inverted`.

Fill in only those you need, always by name.

---

### 260

> **They ask:** The raid after 120 seconds should depend on the difficulty: 4 knights on Standard, 7 on Moderate, 12 on Hard. With Python, please.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DifficultyLevel
from AoE2ScenarioParser.datasets.units import UnitInfo

for level, soldiers in ((DifficultyLevel.STANDARD, 4), (DifficultyLevel.MODERATE, 7), (DifficultyLevel.HARD, 12)):
    raid = tm.add_trigger(f"Raid {level.name}")
    raid.new_condition.difficulty_level(quantity=level)
    raid.new_condition.timer(timer=120)
    for i in range(soldiers):
        raid.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=60 + i % 4, location_y=60 + i // 4)
```

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 261

> **They ask:** My playtester says my scenario is boring in the middle.

**Vitruvius:** Then the middle probably asks the same as the beginning, only with more enemies. Look at the longest stretch without a new trigger. If it is over three minutes, put **one** of these into it:

- something the player believed turns out false
- something he has is taken from him, for a while
- a choice whose price comes later

And cut a third of the enemies. What did he do in the minute before he was bored? Ask him that; it says more than his opinion.

---

[Next page](scenario_v1_04.md)
