# scenario_v1, page 2 of 5

### 87

> **They ask:** My scenario is won in the very first second. Why?
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
>
> win = tm.add_trigger("Win")
> win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
> win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
>
> raid = tm.add_trigger("Raid")
> raid.new_condition.timer(timer=60)
> raid.new_effect.create_object(object_list_unit_id=93, source_player=PlayerId.TWO, location_x=50, location_y=50)
> ```

**Vitruvius:** Before the raid comes, the enemy has no soldiers either, and that is all your victory asks. Let it wait until the raid is there:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

win = tm.add_trigger("Win")
win.new_condition.timer(timer=61)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

raid = tm.add_trigger("Raid")
raid.new_condition.timer(timer=60)
raid.new_effect.create_object(object_list_unit_id=93, source_player=PlayerId.TWO, location_x=50, location_y=50)
```

A trigger does not know what you mean to do later. It sees only this second.

---

### 88

> **They ask:** I need enemy waves: knights, 3 at a time, 60 sec between them

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 60, 120, 180 seconds, and so on.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Effect, 3 times: Create Object: Object Knight, Source Player Player 2, each on its own tile: 10, 40; 11, 40; 12, 40
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Area from 8, 38 to 14, 44, Object Type Military

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear.

---

### 89

> **They ask:** I want to win when I own 10 archers inside the castle yard, but I win as soon as I have 10 archers anywhere.
>
> **1. "Win"** (Enabled on, Looping off)
> - Condition: Own Objects: Quantity 10, Object Archer, Source Player Player 1
> - Effect: Declare Victory: Source Player Player 1, Enabled on

**Vitruvius:** `Own Objects` counts on the whole map and has no area. Use `Objects In Area`:

**1. "Win"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 10, Object Archer, Source Player Player 1, Area from 36, 36 to 44, 44
- Effect: Declare Victory: Source Player Player 1, Enabled on

Set the area to the yard of your castle.

---

### 90

> **They ask:** How do I hand a whole base over to another player but keep the hero?

**Vitruvius:** First the base, then the hero back. In one trigger, from the top:

1. `Change Ownership` with the area of the base, from player 1 to player 2.
2. `Change Ownership` for the hero alone, chosen as a unit, from player 2 to player 1.

The effects run in this order within the same second, so he changes sides and back before anyone sees it. Simpler still, if the story allows it: let him stand outside the area.

---

### 91

> **They ask:** How do I make a unit 10 percent faster or stronger when the trigger takes only whole numbers?

**Vitruvius:** Multiply first, then divide. Two `Modify Attribute` effects in a row: multiply by 11, then divide by 10.

The order does not matter for the result here, but both must be in the same trigger, and the trigger must not loop, or he grows ten percent every second. I have seen empires that tried it.

---

### 92

> **They ask:** Which fields does `change_player_color` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Player Color, `new_effect.change_player_color` takes: `source_player`, `player_color`.

Fill in only those you need, always by name.

---

### 93

> **They ask:** Which fields does `change_player_name` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Player Name, `new_effect.change_player_name` takes: `source_player`, `string_id`, `message`.

Fill in only those you need, always by name.

---

### 94

> **They ask:** Day and night in my scenario: 120 seconds of light, 60 seconds of dark, forever. Write it in Python.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

```python
from AoE2ScenarioParser.datasets.trigger_lists import ColorMood

dusk = tm.add_trigger("Dusk")
dawn = tm.add_trigger("Dawn", enabled=False)

dusk.new_condition.timer(timer=120)
dusk.new_effect.change_color_mood(color_mood=ColorMood.TWILIGHT, quantity=8)
dusk.new_effect.activate_trigger(trigger_id=dawn.trigger_id)

dawn.new_condition.timer(timer=60)
dawn.new_effect.change_color_mood(color_mood=ColorMood.DEFAULT, quantity=8)
dawn.new_effect.activate_trigger(trigger_id=dusk.trigger_id)
```

A timer counts from the moment when its trigger is switched on. That is what makes this simple. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 95

> **They ask:** How do I add a trigger with Python?

**Vitruvius:** With the library AoE2ScenarioParser (`pip install AoE2ScenarioParser`). Open a file, add, and save under another name:

```python
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file("My Scenario.aoe2scenario")
tm = scenario.trigger_manager

hello = tm.add_trigger("Hello")
hello.new_condition.timer(timer=5)
hello.new_effect.send_chat(source_player=1, message="Salve!")

scenario.write_to_file("My Scenario 2.aoe2scenario")
```

Never write over the file you opened. If something goes wrong, the old one is your only way back.

---

### 96

> **They ask:** What parameters can I give `new_condition.objects_in_area`?

**Vitruvius:** For the condition Objects In Area, `new_condition.objects_in_area` takes: `quantity`, `object_list`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `inverted`, `object_state`, `include_changeable_weapon_objects`.

Fill in only those you need, always by name. The four `area_` fields go together.

---

### 97

> **They ask:** Ambush please: 8 militia appear when my soldiers come near a certain place. Only once. With Python, please.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

trap = tm.add_trigger("Ambush")
trap.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=37, area_y1=47, area_x2=43, area_y2=53)
for i in range(8):
    trap.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.TWO, location_x=47 + i % 3, location_y=49 + i // 3)
trap.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=50,
                            area_x1=45, area_y1=47, area_x2=51, area_y2=53)
trap.new_effect.send_chat(source_player=PlayerId.ONE, message="To arms! This road was a trap.")
```

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 98

> **They ask:** What does the effect Disable Unit Targeting do in the scenario editor?

**Vitruvius:** `Disable Unit Targeting` makes units that no right click and no automatic attack can aim at.

---

### 99

> **They ask:** accumulate attribute trigger condition, what is it for

**Vitruvius:** `Accumulate Attribute` is true when the player **has** at least this much of a resource now. What he spent does not count.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=500)
```

---

### 100

> **They ask:** If the player has 5 soldiers or fewer, 8 archers should come to help him, but only once and not in the first 180 seconds.

**Vitruvius:** `Own Fewer Objects` means "at most": with 5, it is true at 5 soldiers as well as at none.

**1. "Relief"** (Enabled on, Looping off)
- Condition: Timer: Timer 180 seconds
- Condition: Own Fewer Objects: Quantity 5, Source Player Player 1, Object Type Military
- Effect, 8 times: Create Object: Object Archer, Source Player Player 1, each on its own tile: 68, 68; 69, 68; 70, 68; 68, 69; 69, 69; 70, 69; 68, 70; 69, 70
- Effect: Change View: Quantity 2, Source Player Player 1, Location 68, 68
- Effect: Send Chat: Source Player Player 1, Message "Help has come!"

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once.

---

### 101

> **They ask:** Can one trigger hold all the soldiers of a big wave? 60 units

**Vitruvius:** Yes, `Create Object` makes one unit, so sixty effects in one trigger, and the game allows far more than that. By hand it is torture; with a loop in Python it is two lines:

```python
for i in range(60):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=2, location_x=60 + i % 10, location_y=60 + i // 10)
```

Each stands on a tile of its own, six rows of ten. Keep this field free of trees and houses.

---

### 102

> **They ask:** When do I use the effect "Enable Technology Stacking"?

**Vitruvius:** `Enable Technology Stacking` lets a technology be researched several times, and its effects add up.

---

### 103

> **They ask:** teleport object trigger effect, what is it for

**Vitruvius:** `Teleport Object` moves units to a tile at once. It looks whether there is room, so of several units usually only one arrives.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.teleport_object(selected_object_ids=hero.reference_id, location_x=40, location_y=60)
```

---

### 104

> **They ask:** Which fields does `change_object_visibility` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Visibility, `new_effect.change_object_visibility` takes: `source_player`, `target_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `visibility_state`, `max_units_affected`, `selected_object_ids`.

Fill in only those you need, always by name. The four `area_` fields go together.

---

### 105

> **They ask:** change object cost trigger effect, what is it for

**Vitruvius:** `Change Object Cost` changes what a unit costs. Because of a bug, first set every cost to -1, then the new price with a second effect. Two kinds of resources are the most.

---

### 106

> **They ask:** Which fields does `enable_disable_object` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Enable/Disable Object, `new_effect.enable_disable_object` takes: `object_list_unit_id`, `source_player`, `enabled`.

Fill in only those you need, always by name.

---

### 107

> **They ask:** When do I use the effect "Acknowledge Multiplayer AI Signal"?

**Vitruvius:** `Acknowledge Multiplayer AI Signal` sets a signal from an AI back, so that it can be heard again.

---

### 108

> **They ask:** I want to make a campaign of my own. What do I need?

**Vitruvius:** Two scenarios that are each worth playing alone, and a thread between them. Make the first, play it to the end, and only then begin the second.

For the thread, store one thing that the player decided and read it in the next scenario (`Store Key Value`, `Load Key Value`). It works only in a campaign.

What shall it be about? Give me an hour of history, or a person, and I propose the two halves.

> **They ask:** Rome and the Gauls, 390 BC

**Vitruvius:** An excellent hour, and a shameful one for Rome. Two halves:

**1. The Geese of Juno.** Night on the Capitol. The men starve, and the sacred geese walk about among them. *Do we eat them?* If yes, you have food and four more soldiers, but when the Gauls climb the wall, nobody cries out. If no, the geese warn you.

**2. Vae Victis.** Brennus weighs the ransom with false weights and throws his sword upon them. You may pay, and win time, or refuse, and fight at once. In the end Camillus comes, and if the geese lived, the men who watched with them stand at your side.

The thread is one number: whether the geese were eaten. Shall I build the first one?

---

### 109

> **They ask:** My score never goes above 1.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation
>
> score = tm.add_variable("SCORE").variable_id
>
> reset = tm.add_trigger("Reset", looping=True)
> reset.new_effect.change_variable(variable=score, operation=Operation.SET, quantity=0)
>
> point = tm.add_trigger("Point", looping=True)
> point.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=0, area_y1=0, area_x2=20, area_y2=20)
> point.new_effect.change_variable(variable=score, operation=Operation.ADD, quantity=1)
> ```

**Vitruvius:** "Reset" loops. Every second it sets the score to 0, and "Point" adds 1 again. Let it run once, at the start:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, Operation

score = tm.add_variable("SCORE").variable_id

reset = tm.add_trigger("Reset")
reset.new_effect.change_variable(variable=score, operation=Operation.SET, quantity=0)

point = tm.add_trigger("Point", looping=True)
point.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=0, area_y1=0, area_x2=20, area_y2=20)
point.new_effect.change_variable(variable=score, operation=Operation.ADD, quantity=1)
```

A variable begins at 0 by itself, so you may also leave "Reset" out.

---

### 110

> **They ask:** What parameters can I give `new_effect.disable_object_selection`?

**Vitruvius:** For the effect Disable Object Selection, `new_effect.disable_object_selection` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 111

> **They ask:** Explain the trigger effect Train Unit.

**Vitruvius:** `Train Unit` begins training units in a building, and the player pays for them.

---

### 112

> **They ask:** What does the effect Attack Move do in the scenario editor?

**Vitruvius:** `Attack Move` sends units to a place, and they fight whatever they meet on the way.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
```

---

### 113

> **They ask:** How do I send endless waves, 8 spearmen each time, one every 60 seconds? In the editor, no programming please.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 60, 120, 180 seconds, and so on.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Effect, 8 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41; 71, 41; 72, 41; 70, 42; 71, 42
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Area from 68, 38 to 74, 44, Object Type Military

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear.

---

### 114

> **They ask:** What does the effect Initiate Research do in the scenario editor?

**Vitruvius:** `Initiate Research` begins a technology in a building, and the player pays for it.

---

### 115

> **They ask:** new_effect.teleport_object: what are the exact parameter names?

**Vitruvius:** For the effect Teleport Object, `new_effect.teleport_object` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 116

> **They ask:** At the start a scout cavalry should say three sentences, one after the other: "I have seen their fires, sir." "More than I could count." "They will be here by dawn." In the editor, no programming please.

**Vitruvius:** Each line is a trigger of its own, 6 seconds after the one before.

**1. "Line 1"** (Enabled on, Looping off)
- Condition: Timer: Timer 3 seconds
- Effect: Display Instructions: Object Scout Cavalry, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "I have seen their fires, sir."

**2. "Line 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 9 seconds
- Effect: Display Instructions: Object Scout Cavalry, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "More than I could count."

**3. "Line 3"** (Enabled on, Looping off)
- Condition: Timer: Timer 15 seconds
- Effect: Display Instructions: Object Scout Cavalry, Source Player Player 1, Display Time 5, Panel Top, Play Sound on, Message "They will be here by dawn."

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins.

---

### 117

> **They ask:** How do I use OR in a trigger? Attack after 600 sec OR when 8 soldiers are in the area. I use AoE2ScenarioParser.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

alarm = tm.add_trigger("Alarm")
alarm.new_condition.timer(timer=600)
alarm.new_condition.or_()
alarm.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=8, area_x1=35, area_y1=35, area_x2=45, area_y2=45)
alarm.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
alarm.new_effect.send_chat(source_player=PlayerId.ONE, message="The garrison has seen you!")
```

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 118

> **They ask:** King of the hill: hold the hill with 10 soldiers for 120 seconds and you win. If you leave, it starts again. Write it in Python.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation

seconds = tm.add_variable("SECONDS").variable_id
hill = dict(area_x1=46, area_y1=26, area_x2=54, area_y2=34)

win = tm.add_trigger("Hill held", description="Hold the hill for 120 seconds.", short_description="Hill held: <SECONDS> of 120 seconds",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.variable_value(variable=seconds, comparison=Comparison.LARGER_OR_EQUAL, quantity=120)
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

### 119

> **They ask:** Vitruvius, build me the night of the geese on the Capitol as a scenario. With a choice, and a proper ending. Definitive Edition.

**Vitruvius:** Gladly, Imperator. Livy tells it: the Romans starved, and still did not touch the geese of Juno. That is why they woke in time.

**How it goes**
1. The player is asked whether the geese shall be eaten.
2. If they are spared, they cry out when the Gauls reach the wall. If they are eaten, there are four more soldiers, and silence.
3. Three waves climb the western wall. Whoever throws them all back wins. If Manlius dies or the temple falls, all is lost.

`geese_of_juno.py`:

> *[File of 8,960 characters, whole in the lesson itself.]*

Run it with `python geese_of_juno.py`, and put the finished file into your scenario folder.

**What I would look at first.** The victory waits until all three waves have come; otherwise you would win in the first second, for then there are no Gauls either. At the end it stores whether the geese were eaten. That helps only if you later build a second scenario and play both as a campaign.

I have played the triggers through outside the game, with both answers. How hard the fight is, only you can find out: the numbers stand at the top, in `WAVES`.

---

### 120

> **They ask:** The player gets 100 gold for reaching the tower. He gets it every second and is rich in no time!
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
>
> prize = tm.add_trigger("Prize", looping=True)
> prize.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=38, area_y1=38, area_x2=42, area_y2=42)
> prize.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=100)
> ```

**Vitruvius:** He stands there longer than a second, and a looping trigger pays again each time. Turn `Looping` off, then it pays once:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation

prize = tm.add_trigger("Prize")
prize.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=38, area_y1=38, area_x2=42, area_y2=42)
prize.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=100)
```

If you want an income for holding the tower, leave it on and add a `Timer` of 30 seconds.

---

### 121

> **They ask:** When do I use the condition "Compare Variables"?

**Vitruvius:** `Compare Variables` compares two variables with each other.

---

### 122

> **They ask:** Quest: gather 500 food, give it away, and get Ballistics for it.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his food must begin again.

**1. "The gift"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Gather 500 food for the king."
- Short Description: "Gather 500 food."
- Condition: Accumulate Attribute: Quantity 500, Resource Food, Source Player Player 1
- Effect: Tribute: Quantity 500, Resource Food, Source Player Player 1, Target Player Gaia
- Effect: Research Technology: Source Player Player 1, Technology Ballistics, Force Research Technology 0
- Effect: Send Chat: Source Player Player 1, Message "The king thanks you and teaches your people Ballistics."

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Ballistics, switch on `Force Technology` in the effect.

---

### 123

> **They ask:** Explain the trigger effect Change Object Name.

**Vitruvius:** `Change Object Name` changes the name that is shown for units. Good for heroes, signs and waypoints.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_object_name(selected_object_ids=hero.reference_id, source_player=PlayerId.ONE, message="Horatius")
```

---

### 124

> **They ask:** How do I make the map dark after 180 seconds and bright again 90 seconds later, over and over? In the editor, no programming please.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

**1. "Dusk"** (Enabled on, Looping off)
- Condition: Timer: Timer 180 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Darkness
- Effect: Activate Trigger: Trigger "Dawn"

**2. "Dawn"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 90 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Default
- Effect: Activate Trigger: Trigger "Dusk"

A timer counts from the moment when its trigger is switched on. That is what makes this simple.

---

### 125

> **They ask:** Explain the trigger condition Timer.

**Vitruvius:** `Timer` is true when so many seconds have passed since **its own trigger** was switched on. Inverted, it is true until then.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.timer(timer=60)
```

---

### 126

> **They ask:** The raid after 60 seconds should depend on the difficulty: 4 militia on Standard, 7 on Moderate, 12 on Hard.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

**1. "Raid STANDARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 3
- Condition: Timer: Timer 60 seconds
- Effect, 4 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60

**2. "Raid MODERATE"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 2
- Condition: Timer: Timer 60 seconds
- Effect, 7 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61

**3. "Raid HARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 1
- Condition: Timer: Timer 60 seconds
- Effect, 12 times: Create Object: Object Militia, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61; 63, 61; 60, 62; 61, 62; 62, 62; 63, 62

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow.

---

### 127

> **They ask:** The player has to bring his scout to the harbour and gets 100 gold for it. If the scout dies, he loses. Write it in Python.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

hero = next(u for u in scenario.unit_manager.get_player_units(PlayerId.ONE) if u.unit_const == UnitInfo.SCOUT_CAVALRY.ID)

goal = tm.add_trigger("Reach the place", description="Bring the scout to the harbour.", short_description="Bring the scout to the harbour.",
                      display_as_objective=True, display_on_screen=True)
goal.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=10, area_y1=10, area_x2=14, area_y2=14)
goal.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=100)
goal.new_effect.send_chat(source_player=PlayerId.ONE, message="You have arrived. 100 gold for you.")

lost = tm.add_trigger("The scout is dead")
lost.new_condition.destroy_object(unit_object=hero.reference_id)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

`Bring Object To Area` needs one certain unit, standing on the map already. So place the scout first. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 128

> **They ask:** Explain the trigger effect Change Object Range.

**Vitruvius:** `Change Object Range` changes how far units shoot.

---

### 129

> **They ask:** What parameters can I give `new_effect.change_diplomacy`?

**Vitruvius:** For the effect Change Diplomacy, `new_effect.change_diplomacy` takes: `diplomacy`, `source_player`, `target_player`, `mutual_diplomacy`.

Fill in only those you need, always by name.

---

### 130

> **They ask:** What does the effect Unlock Gate do in the scenario editor?

**Vitruvius:** `Unlock Gate` unlocks gates again.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

---

### 131

> **They ask:** What parameters can I give `new_effect.declare_victory`?

**Vitruvius:** For the effect Declare Victory, `new_effect.declare_victory` takes: `source_player`, `enabled`.

Fill in only those you need, always by name.

---

### 132

> **They ask:** The player has 25 minutes to destroy the enemy monastery. Show the time, and let him lose if he is late. In the editor, no programming please.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

**1. "Raze it"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Destroy the monastery within 25 minutes."
- Short Description: "Destroy the monastery."
- Condition: Destroy Object: Unit your Monastery
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 25, Time Unit Minutes, Timer 1, Message "Time left: <TIMER>"

**3. "Too late"** (Enabled on, Looping off)
- Condition: Timer: Timer 1500 seconds
- Effect: Declare Victory: Source Player Player 1, Enabled off

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 25 minutes, 1500 seconds.

---

### 133

> **They ask:** What does the effect Load Key Value do in the scenario editor?

**Vitruvius:** `Load Key Value` reads a number that an earlier scenario of the same campaign has stored. Outside a campaign it does nothing.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.load_key_value(variable=score.variable_id, message="score", quantity=0)
```

---

### 134

> **They ask:** new_condition.chance: what are the exact parameter names?

**Vitruvius:** For the condition Chance, `new_condition.chance` takes: `quantity`.

Fill in only those you need, always by name.

---

### 135

> **They ask:** How do I make an objective "bring the trade cart to the bridge"? With 200 gold as a reward, and defeat if he dies. I use AoE2ScenarioParser.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

hero = next(u for u in scenario.unit_manager.get_player_units(PlayerId.ONE) if u.unit_const == UnitInfo.TRADE_CART_EMPTY.ID)

goal = tm.add_trigger("Reach the place", description="Bring the trade cart to the bridge.", short_description="Bring the trade cart to the bridge.",
                      display_as_objective=True, display_on_screen=True)
goal.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=68, area_y1=38, area_x2=72, area_y2=42)
goal.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=200)
goal.new_effect.send_chat(source_player=PlayerId.ONE, message="You have arrived. 200 gold for you.")

lost = tm.add_trigger("The trade cart is dead")
lost.new_condition.destroy_object(unit_object=hero.reference_id)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

`Bring Object To Area` needs one certain unit, standing on the map already. So place the trade cart first. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 136

> **They ask:** 3 waves of 5 spearmen, one every 90 seconds, and when the last is beaten I win. I use AoE2ScenarioParser.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

waves = tm.add_variable("WAVES").variable_id

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=90)
wave.new_condition.variable_value(variable=waves, comparison=Comparison.LESS, quantity=3)
for i in range(5):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=40 + i % 3, location_y=70 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
wave.new_effect.change_variable(variable=waves, operation=Operation.ADD, quantity=1)

win = tm.add_trigger("All waves beaten")
win.new_condition.variable_value(variable=waves, comparison=Comparison.EQUAL, quantity=3)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 137

> **They ask:** Explain the trigger condition Script Call.

**Vitruvius:** `Script Call` asks an XS function, which must answer with a `bool`.

---

### 138

> **They ask:** What does the effect Disable Object Deletion do in the scenario editor?

**Vitruvius:** `Disable Object Deletion` forbids the player to delete units.

---

### 139

> **They ask:** How long should my first scenario be?

**Vitruvius:** Ten minutes. Three objectives, one surprise, one ending. A short one you can test twenty times in an evening; an hour-long one you will test twice, and the faults sit in the second half.

---

### 140

> **They ask:** What parameters can I give `new_condition.technology_state`?

**Vitruvius:** For the condition Technology State, `new_condition.technology_state` takes: `quantity`, `source_player`, `technology`, `inverted`.

Fill in only those you need, always by name.

---

### 141

> **They ask:** When do I use the effect "Freeze Object"?

**Vitruvius:** `Freeze Object` stops units and sets them to "no attack".

---

### 142

> **They ask:** When do I use the condition "Units Garrisoned"?

**Vitruvius:** `Units Garrisoned` is true when at least so many units sit inside a building or a unit.

---

### 143

> **They ask:** Which fields does `change_object_speed` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Speed, `new_effect.change_object_speed` takes: `quantity`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 144

> **They ask:** change player name trigger effect, what is it for

**Vitruvius:** `Change Player Name` changes the name that is shown for a player.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_player_name(source_player=PlayerId.TWO, message="Brennus")
```

---

### 145

> **They ask:** Quest: gather 1000 food, give it away, and get Loom for it. I work in the scenario editor.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his food must begin again.

**1. "The gift"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Gather 1000 food for the king."
- Short Description: "Gather 1000 food."
- Condition: Accumulate Attribute: Quantity 1000, Resource Food, Source Player Player 1
- Effect: Tribute: Quantity 1000, Resource Food, Source Player Player 1, Target Player Gaia
- Effect: Research Technology: Source Player Player 1, Technology Loom, Force Research Technology 0
- Effect: Send Chat: Source Player Player 1, Message "The king thanks you and teaches your people Loom."

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Loom, switch on `Force Technology` in the effect.

---

### 146

> **They ask:** Explain the trigger effect Create Object.

**Vitruvius:** `Create Object` creates one unit or building on a tile. For ten soldiers you need ten effects.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.create_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.TWO, location_x=40, location_y=40)
```

---

### 147

> **They ask:** How do I make the attacks stop after 10 waves and then end the game? 4 woad raiders per wave, 60 seconds apart.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

You need the variable WAVES.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Condition: Variable Value: Quantity 10, Variable WAVES, Comparison Less
- Effect, 4 times: Create Object: Object Woad Raider, Source Player Player 2, each on its own tile: 12, 12; 13, 12; 14, 12; 12, 13
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable WAVES

**2. "All waves beaten"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 10, Variable WAVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come.

---

### 148

> **They ask:** Day and night in my scenario: 180 seconds of light, 90 seconds of dark, forever. Write it in Python.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

```python
from AoE2ScenarioParser.datasets.trigger_lists import ColorMood

dusk = tm.add_trigger("Dusk")
dawn = tm.add_trigger("Dawn", enabled=False)

dusk.new_condition.timer(timer=180)
dusk.new_effect.change_color_mood(color_mood=ColorMood.NIGHT, quantity=8)
dusk.new_effect.activate_trigger(trigger_id=dawn.trigger_id)

dawn.new_condition.timer(timer=90)
dawn.new_effect.change_color_mood(color_mood=ColorMood.DEFAULT, quantity=8)
dawn.new_effect.activate_trigger(trigger_id=dusk.trigger_id)
```

A timer counts from the moment when its trigger is switched on. That is what makes this simple. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 149

> **They ask:** If the player has 3 soldiers or fewer, 6 archers should come to help him, but only once and not in the first 60 seconds.

**Vitruvius:** `Own Fewer Objects` means "at most": with 3, it is true at 3 soldiers as well as at none.

**1. "Relief"** (Enabled on, Looping off)
- Condition: Timer: Timer 60 seconds
- Condition: Own Fewer Objects: Quantity 3, Source Player Player 1, Object Type Military
- Effect, 6 times: Create Object: Object Archer, Source Player Player 1, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41; 71, 41; 72, 41
- Effect: Change View: Quantity 2, Source Player Player 1, Location 70, 40
- Effect: Send Chat: Source Player Player 1, Message "Help has come!"

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once.

---

### 150

> **They ask:** How can my scenario be harder on Hard? I want 2, 4 or 8 spearmen after 180 seconds. In the editor, no programming please.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

**1. "Raid STANDARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 3
- Condition: Timer: Timer 180 seconds
- Effect, 2 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60

**2. "Raid MODERATE"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 2
- Condition: Timer: Timer 180 seconds
- Effect, 4 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60

**3. "Raid HARD"** (Enabled on, Looping off)
- Condition: Difficulty Level: Quantity 1
- Condition: Timer: Timer 180 seconds
- Effect, 8 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 60, 60; 61, 60; 62, 60; 63, 60; 60, 61; 61, 61; 62, 61; 63, 61

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow.

---

### 151

> **They ask:** Explain the trigger effect Change Object Armor.

**Vitruvius:** `Change Object Armor` changes the armour of units against one class of attack. At most 255 in one effect.

---

### 152

> **They ask:** Which fields does `change_object_cost` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Cost, `new_effect.change_object_cost` takes: `object_list_unit_id`, `source_player`, `resource_1`, `resource_1_quantity`, `resource_2`, `resource_2_quantity`, `resource_3`, `resource_3_quantity`.

Fill in only those you need, always by name.

---

### 153

> **They ask:** The player has 10 minutes to destroy the enemy monastery. Show the time, and let him lose if he is late.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

**1. "Raze it"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Destroy the monastery within 10 minutes."
- Short Description: "Destroy the monastery."
- Condition: Destroy Object: Unit your Monastery
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 10, Time Unit Minutes, Timer 1, Message "Time left: <TIMER>"

**3. "Too late"** (Enabled on, Looping off)
- Condition: Timer: Timer 600 seconds
- Effect: Declare Victory: Source Player Player 1, Enabled off

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 10 minutes, 600 seconds.

---

### 154

> **They ask:** When do I use the effect "Store Key Value"?

**Vitruvius:** `Store Key Value` stores a variable under a name for the next scenario of the same campaign. Outside a campaign it does nothing.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.store_key_value(variable=score.variable_id, message="score")
```

---

### 155

> **They ask:** When do I use the effect "Change View"?

**Vitruvius:** `Change View` moves the camera of a player to a place. With `Scroll` it glides, without it jumps.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=40, scroll=True, quantity=2)
```

---

### 156

> **They ask:** Which fields does `variable_value` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Variable Value, `new_condition.variable_value` takes: `quantity`, `inverted`, `variable`, `comparison`.

Fill in only those you need, always by name.

---

### 157

> **They ask:** 6 waves of 5 militia, one every 45 seconds, and when the last is beaten I win. I use AoE2ScenarioParser.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

waves = tm.add_variable("WAVES").variable_id

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
wave.new_condition.variable_value(variable=waves, comparison=Comparison.LESS, quantity=6)
for i in range(5):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.TWO, location_x=40 + i % 3, location_y=70 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
wave.new_effect.change_variable(variable=waves, operation=Operation.ADD, quantity=1)

win = tm.add_trigger("All waves beaten")
win.new_condition.variable_value(variable=waves, comparison=Comparison.EQUAL, quantity=6)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 158

> **They ask:** If the player has 8 soldiers or fewer, 6 long swordsmen should come to help him, but only once and not in the first 180 seconds.

**Vitruvius:** `Own Fewer Objects` means "at most": with 8, it is true at 8 soldiers as well as at none.

**1. "Relief"** (Enabled on, Looping off)
- Condition: Timer: Timer 180 seconds
- Condition: Own Fewer Objects: Quantity 8, Source Player Player 1, Object Type Military
- Effect, 6 times: Create Object: Object Long Swordsman, Source Player Player 1, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41; 71, 41; 72, 41
- Effect: Change View: Quantity 2, Source Player Player 1, Location 70, 40
- Effect: Send Chat: Source Player Player 1, Message "Help has come!"

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once.

---

### 159

> **They ask:** new_effect.initiate_research: what are the exact parameter names?

**Vitruvius:** For the effect Initiate Research, `new_effect.initiate_research` takes: `source_player`, `technology`, `selected_object_ids`.

Fill in only those you need, always by name.

---

### 160

> **They ask:** In the duel Brennus should give up when he has less than 20 hit points, and become an ally.

**Vitruvius:** One condition looks at his hit points, the other makes sure that he still lives.

**1. "He yields"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 20, Unit your Knight, Comparison Less
- Condition: Destroy Object: Unit your Knight, Inverted on
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 1, Target Player Player 2
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 1
- Effect: Send Chat: Source Player Player 1, Message "Enough! I yield."

The stance must be changed twice, once for each side: the effect works in one direction only. A very strong blow can still kill him before the next second; give him more hit points if that happens.

---

### 161

> **They ask:** countdown of 30 minutes, survive = win, town center gone = lose With Python, please.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=30, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Hold out: <TIMER>")

win = tm.add_trigger("Survive", description="Hold your Town Center for 30 minutes.", short_description="Hold your Town Center.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.display_timer_triggered(timer_id=1)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

lost = tm.add_trigger("Lost")
lost.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

A player without any Town Center at the start would lose in the first second. Place one before you test. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 162

> **They ask:** What does the effect Stop Object do in the scenario editor?

**Vitruvius:** `Stop Object` lets units stop what they are doing.

---

### 163

> **They ask:** How do I make the map dark after 300 seconds and bright again 150 seconds later, over and over? Write it in Python.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

```python
from AoE2ScenarioParser.datasets.trigger_lists import ColorMood

dusk = tm.add_trigger("Dusk")
dawn = tm.add_trigger("Dawn", enabled=False)

dusk.new_condition.timer(timer=300)
dusk.new_effect.change_color_mood(color_mood=ColorMood.DARKNESS, quantity=8)
dusk.new_effect.activate_trigger(trigger_id=dawn.trigger_id)

dawn.new_condition.timer(timer=150)
dawn.new_effect.change_color_mood(color_mood=ColorMood.DEFAULT, quantity=8)
dawn.new_effect.activate_trigger(trigger_id=dusk.trigger_id)
```

A timer counts from the moment when its trigger is switched on. That is what makes this simple. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 164

> **They ask:** What parameters can I give `new_condition.diplomacy_state`?

**Vitruvius:** For the condition Diplomacy State, `new_condition.diplomacy_state` takes: `quantity`, `source_player`, `inverted`, `target_player`.

Fill in only those you need, always by name.

---

### 165

> **They ask:** When do I use the effect "Deactivate Trigger"?

**Vitruvius:** `Deactivate Trigger` switches another trigger off.

---

### 166

> **They ask:** What parameters can I give `new_effect.modify_resource`?

**Vitruvius:** For the effect Modify Resource, `new_effect.modify_resource` takes: `quantity`, `tribute_list`, `source_player`, `operation`.

Fill in only those you need, always by name.

---

### 167

> **They ask:** What parameters can I give `new_condition.researching_tech`?

**Vitruvius:** For the condition Researching Tech, `new_condition.researching_tech` takes: `source_player`, `technology`, `inverted`.

Fill in only those you need, always by name.

---

### 168

> **They ask:** The raid after 60 seconds should depend on the difficulty: 2 cavalry archers on Standard, 4 on Moderate, 8 on Hard. I use AoE2ScenarioParser.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DifficultyLevel
from AoE2ScenarioParser.datasets.units import UnitInfo

for level, soldiers in ((DifficultyLevel.STANDARD, 2), (DifficultyLevel.MODERATE, 4), (DifficultyLevel.HARD, 8)):
    raid = tm.add_trigger(f"Raid {level.name}")
    raid.new_condition.difficulty_level(quantity=level)
    raid.new_condition.timer(timer=60)
    for i in range(soldiers):
        raid.new_effect.create_object(object_list_unit_id=UnitInfo.CAVALRY_ARCHER.ID, source_player=PlayerId.TWO, location_x=60 + i % 4, location_y=60 + i // 4)
```

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 169

> **They ask:** I made a trigger that should answer when another one is done, but it never runs.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
>
> first = tm.add_trigger("First")
> first.new_condition.timer(timer=20)
> first.new_effect.send_chat(source_player=PlayerId.ONE, message="Who goes there?")
>
> second = tm.add_trigger("Second", enabled=False)
> second.new_condition.timer(timer=5)
> second.new_effect.send_chat(source_player=PlayerId.ONE, message="A friend.")
> ```

**Vitruvius:** "Second" begins switched off, which is right, but nobody switches it on. Add one effect to "First":

```python
from AoE2ScenarioParser.datasets.players import PlayerId

first = tm.add_trigger("First")
first.new_condition.timer(timer=20)
first.new_effect.send_chat(source_player=PlayerId.ONE, message="Who goes there?")

second = tm.add_trigger("Second", enabled=False)
second.new_condition.timer(timer=5)
second.new_effect.send_chat(source_player=PlayerId.ONE, message="A friend.")

first.new_effect.activate_trigger(trigger_id=second.trigger_id)
```

When a trigger sleeps for ever, look first whether any `Activate Trigger` names it.

---

### 170

> **They ask:** If I collect 1500 gold, it should be taken from me and I get the technology Bloodlines. I use AoE2ScenarioParser.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his gold must begin again.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute

quest = tm.add_trigger("The gift", description="Gather 1500 gold for the king.", short_description="Gather 1500 gold.",
                       display_as_objective=True, display_on_screen=True)
quest.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=1500)
quest.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.GAIA, tribute_list=Attribute.GOLD_STORAGE, quantity=1500)
quest.new_effect.research_technology(source_player=PlayerId.ONE, technology=TechInfo.BLOODLINES.ID)
quest.new_effect.send_chat(source_player=PlayerId.ONE, message="The king thanks you and teaches your people Bloodlines.")
```

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Bloodlines, switch on `Force Technology` in the effect. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 171

> **They ask:** I need enemy waves: archers, 6 at a time, 45 sec between them Write it in Python.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 45, 90, 135 seconds, and so on.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
for i in range(6):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.TWO, location_x=68 + i % 3, location_y=68 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                            location_x=40, location_y=40, area_x1=66, area_y1=66, area_x2=72, area_y2=72)
```

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 172

> **They ask:** If the player has 5 soldiers or fewer, 5 militia should come to help him, but only once and not in the first 60 seconds. With Python, please.

**Vitruvius:** `Own Fewer Objects` means "at most": with 5, it is true at 5 soldiers as well as at none.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

relief = tm.add_trigger("Relief")
relief.new_condition.timer(timer=60)
relief.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5)
for i in range(5):
    relief.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.ONE, location_x=70 + i % 3, location_y=40 + i // 3)
relief.new_effect.change_view(source_player=PlayerId.ONE, location_x=70, location_y=40, scroll=True, quantity=2)
relief.new_effect.send_chat(source_player=PlayerId.ONE, message="Help has come!")
```

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 173

> **They ask:** Which fields does `create_garrisoned_object` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Create Garrisoned Object, `new_effect.create_garrisoned_object` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_list_unit_id_2`, `selected_object_ids`, `max_units_affected`, `disable_sound`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 174

> **They ask:** How do I make a short dialogue at the beginning? A monk speaks three lines. In the editor, no programming please.

**Vitruvius:** Each line is a trigger of its own, 7 seconds after the one before.

**1. "Line 1"** (Enabled on, Looping off)
- Condition: Timer: Timer 3 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 6, Panel Top, Play Sound on, Message "The relic is gone."

**2. "Line 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 10 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 6, Panel Top, Play Sound on, Message "The door was not broken."

**3. "Line 3"** (Enabled on, Looping off)
- Condition: Timer: Timer 17 seconds
- Effect: Display Instructions: Object Monk, Source Player Player 1, Display Time 6, Panel Top, Play Sound on, Message "So one of us has the key."

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins.

---

[Next page](scenario_v1_03.md)
