# scenario_v1, page 5 of 5

### 346

> **They ask:** change train location trigger effect, what is it for

**Vitruvius:** `Change Train Location` moves the training of a unit to another building.

---

### 347

> **They ask:** Which fields does `change_object_stance` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Stance, `new_effect.change_object_stance` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `attack_stance`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 348

> **They ask:** I want to win when I own 10 archers inside the castle yard, but I win as soon as I have 10 archers anywhere.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> win = tm.add_trigger("Win")
> win.new_condition.own_objects(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=10)
> win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
> ```

**Vitruvius:** `Own Objects` counts on the whole map and has no area. Use `Objects In Area`:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo

win = tm.add_trigger("Win")
win.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=10,
                                  area_x1=36, area_y1=36, area_x2=44, area_y2=44)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

Set the area to the yard of your castle.

---

### 349

> **They ask:** How do I make a toll gate? 300 gold, with a yes/no question. I use AoE2ScenarioParser.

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
ask.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=300)
ask.new_effect.create_decision(decision_id=1, message="The gate opens for 300 gold.", message_option1="Pay", message_option2="Turn back")

paid = tm.add_trigger("Paid")
paid.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
paid.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.GOLD_STORAGE, quantity=300)
paid.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 350

> **They ask:** I have never made a scenario. Where do I start?

**Vitruvius:** With one map and one trigger. In the main menu choose Single Player, then Editors, then Create Scenario.

1. Paint a little land, and give player 1 a Town Center and some soldiers.
2. Open the Triggers tab and press `New`.
3. Press `New Condition` and choose `Timer`, 5 seconds.
4. Press `New Effect` and choose `Send Chat`, player 1, "Salve!".
5. Save, and test with Ctrl and the space bar.

If the greeting appears after five seconds, you have understood the most important thing. Then come back, and we add an enemy.

---

### 351

> **They ask:** Can I show instructions to only one player in multiplayer?

**Vitruvius:** No. `Display Instructions` is seen by all players, whatever the Source Player is; he only lends the colour and the picture. For a message to one player use `Send Chat`, which goes to the player you name.

For secrets in a multiplayer map this matters. I would not write "the traitor is at the mill" into a panel.

---

### 352

> **They ask:** How do I use OR in a trigger? Attack after 300 sec OR when 8 soldiers are in the area. I work in the scenario editor.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

**1. "Alarm"** (Enabled on, Looping off)
- Condition: Timer: Timer 300 seconds
- Condition: Or
- Condition: Objects In Area: Quantity 8, Source Player Player 1, Area from 35, 35 to 45, 45, Object Type Military
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "The garrison has seen you!"

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C.

---

### 353

> **They ask:** 10 waves of 4 knights, one every 45 seconds, and when the last is beaten I win.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

You need the variable WAVES.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 45 seconds
- Condition: Variable Value: Quantity 10, Variable WAVES, Comparison Less
- Effect, 4 times: Create Object: Object Knight, Source Player Player 2, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable WAVES

**2. "All waves beaten"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 10, Variable WAVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come.

---

### 354

> **They ask:** Which fields does `modify_object_attribute` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Modify Object Attribute, `new_effect.modify_object_attribute` takes: `object_list_unit_id`, `source_player`, `object_attributes`, `selected_object_ids`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `operation`, `message`, `quantity`, `armour_attack_quantity`, `armour_attack_class`, `object_filter`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 355

> **They ask:** My score never goes above 1.
>
> You need the variable SCORE.
>
> **1. "Reset"** (Enabled on, Looping **on**)
> - No condition: it runs at once when it is switched on
> - Effect: Change Variable: Quantity 0, Operation Set, Variable SCORE
>
> **2. "Point"** (Enabled on, Looping **on**)
> - Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 0, 0 to 20, 20
> - Effect: Change Variable: Quantity 1, Operation Add, Variable SCORE

**Vitruvius:** "Reset" loops. Every second it sets the score to 0, and "Point" adds 1 again. Let it run once, at the start:

You need the variable SCORE.

**1. "Reset"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SCORE

**2. "Point"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 0, 0 to 20, 20
- Effect: Change Variable: Quantity 1, Operation Add, Variable SCORE

A variable begins at 0 by itself, so you may also leave "Reset" out.

---

### 356

> **They ask:** Description or short description, what is shown where?

**Vitruvius:** The **description** stands in the Objectives window, if "Display as objective" is on. The **short description** stands at the right side of the screen during the game, if "Display on Screen" is on. If you do not see it, press F4 a few times.

Write the whole task into the first and four or five words into the second. When the conditions of the trigger are met, both are marked as done.

---

### 357

> **They ask:** patrol trigger effect, what is it for

**Vitruvius:** `Patrol` lets units walk to a place and back, again and again.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.patrol(selected_object_ids=hero.reference_id, location_x=40, location_y=60)
```

---

### 358

> **They ask:** new_condition.object_has_target: what are the exact parameter names?

**Vitruvius:** For the condition Object Has Target, `new_condition.object_has_target` takes: `unit_object`, `next_object`, `object_list`, `object_group`, `object_type`, `inverted`.

Fill in only those you need, always by name.

---

### 359

> **They ask:** new_effect.clear_instructions: what are the exact parameter names?

**Vitruvius:** For the effect Clear Instructions, `new_effect.clear_instructions` takes: `instruction_panel_position`.

Fill in only those you need, always by name.

---

### 360

> **They ask:** Which fields does `change_object_range` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object Range, `new_effect.change_object_range` takes: `quantity`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `operation`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 361

> **They ask:** What does the condition AI Signal Multiplayer do in the scenario editor?

**Vitruvius:** `AI Signal Multiplayer` hears a signal that a computer player sends from his AI script, by its number.

---

### 362

> **They ask:** Which fields does `change_train_location` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Train Location, `new_effect.change_train_location` takes: `object_list_unit_id`, `source_player`, `object_list_unit_id_2`, `button_location`.

Fill in only those you need, always by name.

---

### 363

> **They ask:** What does the condition Difficulty Level do in the scenario editor?

**Vitruvius:** `Difficulty Level` is true on one level of difficulty.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.difficulty_level(quantity=DifficultyLevel.HARD)
```

---

### 364

> **They ask:** new_effect.change_object_attack: what are the exact parameter names?

**Vitruvius:** For the effect Change Object Attack, `new_effect.change_object_attack` takes: `armour_attack_quantity`, `armour_attack_class`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `operation`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 365

> **They ask:** When do I use the condition "Or"?

**Vitruvius:** `Or` joins the condition directly above and the one directly below: one of them is enough.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.or_()
```

It has no fields to fill in.

---

### 366

> **They ask:** What parameters can I give `new_effect.tribute`?

**Vitruvius:** For the effect Tribute, `new_effect.tribute` takes: `quantity`, `tribute_list`, `source_player`, `target_player`.

Fill in only those you need, always by name.

---

### 367

> **They ask:** My hero has died and the player did not notice. What can I do better?

**Vitruvius:** Three things in the trigger that sees his death:

1. `Change View`, so that the player sees the place.
2. `Display Instructions` with one sentence, and not "You have lost", but what it means: "Nobody is left who knows the way."
3. The defeat itself in a second trigger, six seconds later.

A defeat in the same second feels like a fault of the game. Six seconds later it is a story.

---

### 368

> **They ask:** new_condition.research_technology: what are the exact parameter names?

**Vitruvius:** For the condition Research Technology, `new_condition.research_technology` takes: `source_player`, `technology`, `inverted`.

Fill in only those you need, always by name.

---

### 369

> **They ask:** What does the effect Lock Gate do in the scenario editor?

**Vitruvius:** `Lock Gate` locks gates, so that even their owner cannot pass.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.lock_gate(selected_object_ids=gate.reference_id)
```

---

### 370

> **They ask:** How do I test what player 2 sees in my scenario?

**Vitruvius:** Start the test from the editor with Ctrl and the space bar. In the running test, Ctrl, Shift and F2 let you control player 2; with F1 you come back to player 1.

So you can walk the enemy into your own ambush and see whether it closes.

---

### 371

> **They ask:** Day and night in my scenario: 240 seconds of light, 120 seconds of dark, forever.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

**1. "Dusk"** (Enabled on, Looping off)
- Condition: Timer: Timer 240 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Twilight
- Effect: Activate Trigger: Trigger "Dawn"

**2. "Dawn"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 120 seconds
- Effect: Change Color Mood: Quantity 8, Color Mood Default
- Effect: Activate Trigger: Trigger "Dusk"

A timer counts from the moment when its trigger is switched on. That is what makes this simple.

---

### 372

> **They ask:** Which fields does `change_color_mood` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Color Mood, `new_effect.change_color_mood` takes: `quantity`, `color_mood`.

Fill in only those you need, always by name.

---

### 373

> **They ask:** The player has 15 minutes to destroy the enemy monastery. Show the time, and let him lose if he is late. I use AoE2ScenarioParser.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

target = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.MONASTERY.ID)

win = tm.add_trigger("Raze it", description="Destroy the monastery within 15 minutes.", short_description="Destroy the monastery.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.destroy_object(unit_object=target.reference_id)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=15, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Time left: <TIMER>")

late = tm.add_trigger("Too late")
late.new_condition.timer(timer=900)
late.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 15 minutes, 900 seconds. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 374

> **They ask:** How do I make the attacks stop after 5 waves and then end the game? 4 knights per wave, 90 seconds apart.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

You need the variable WAVES.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 90 seconds
- Condition: Variable Value: Quantity 5, Variable WAVES, Comparison Less
- Effect, 4 times: Create Object: Object Knight, Source Player Player 2, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable WAVES

**2. "All waves beaten"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 5, Variable WAVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come.

---

### 375

> **They ask:** When player 1 walks into the valley, 6 long swordsmen should jump out at him. Write it in Python.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

trap = tm.add_trigger("Ambush")
trap.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=37, area_y1=27, area_x2=43, area_y2=33)
for i in range(6):
    trap.new_effect.create_object(object_list_unit_id=UnitInfo.LONG_SWORDSMAN.ID, source_player=PlayerId.TWO, location_x=47 + i % 3, location_y=29 + i // 3)
trap.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=30,
                            area_x1=45, area_y1=27, area_x2=51, area_y2=33)
trap.new_effect.send_chat(source_player=PlayerId.ONE, message="Behind you!")
```

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 376

> **They ask:** When do I use the condition "Capture Object"?

**Vitruvius:** `Capture Object` is true when this unit belongs to the player, for example a relic cart or a converted hero.

---

### 377

> **They ask:** Mission: raze the dock in 25 minutes or lose. Which triggers? I work in the scenario editor.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

**1. "Raze it"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Destroy the dock within 25 minutes."
- Short Description: "Destroy the dock."
- Condition: Destroy Object: Unit your Dock
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 25, Time Unit Minutes, Timer 1, Message "Time left: <TIMER>"

**3. "Too late"** (Enabled on, Looping off)
- Condition: Timer: Timer 1500 seconds
- Effect: Declare Victory: Source Player Player 1, Enabled off

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 25 minutes, 1500 seconds.

---

### 378

> **They ask:** new_condition.script_call: what are the exact parameter names?

**Vitruvius:** For the condition Script Call, `new_condition.script_call` takes: `xs_function`.

Fill in only those you need, always by name.

---

### 379

> **They ask:** Which fields does `change_variable` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Variable, `new_effect.change_variable` takes: `quantity`, `operation`, `variable`, `message`.

Fill in only those you need, always by name.

---

### 380

> **They ask:** Explain the trigger effect Send Chat.

**Vitruvius:** `Send Chat` writes a line into the chat of a player. The same line twice is shown only once. Good for finding faults: let each trigger report itself.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.send_chat(source_player=PlayerId.ONE, message="The bridge is down!")
```

---

### 381

> **They ask:** Which fields does `display_timer_triggered` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Display Timer Triggered, `new_condition.display_timer_triggered` takes: `timer_id`, `inverted`.

Fill in only those you need, always by name.

---

### 382

> **They ask:** When do I use the condition "Own Objects"?

**Vitruvius:** `Own Objects` is true when the player has at least so many objects, anywhere on the map.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.own_objects(source_player=PlayerId.ONE, object_list=UnitInfo.ARCHER.ID, quantity=10)
```

---

### 383

> **They ask:** Which fields does `remove_object` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Remove Object, `new_effect.remove_object` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `object_state`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 384

> **They ask:** new_condition.difficulty_level: what are the exact parameter names?

**Vitruvius:** For the condition Difficulty Level, `new_condition.difficulty_level` takes: `quantity`, `inverted`.

Fill in only those you need, always by name.

---

### 385

> **They ask:** research technology trigger effect, what is it for

**Vitruvius:** `Research Technology` gives a player a technology at once and for nothing. With `Force Technology` even one that his civilization does not have.

---

### 386

> **They ask:** When do I use the effect "Create Decision"?

**Vitruvius:** `Create Decision` asks the player a question with two answers. `Decision Triggered` then tells you which he chose.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.create_decision(decision_id=1, message="Will you pay the toll?", message_option1="Yes", message_option2="No")
```

---

### 387

> **They ask:** Give me an idea for a scenario with Julius Caesar, nothing with big battles

**Vitruvius:** **The Ransom.** Young Caesar has been caught by pirates. They want twenty talents for him; he laughs and says he is worth fifty.

1. You have no army, only him and two companions, free to walk about on the island.
2. Three small tasks win the respect of the pirates, or their fear: a contest, a poem, a theft. Each raises a variable.
3. The ransom comes after some minutes. You are free. He had told them, as a joke, that he would crucify them all.
4. The second half: three ships, the same island, at night. Whom you won over in the first half does not fight now.

That is one place seen twice, which spares you a second map, and one variable that remembers. Plutarch tells the story. Shall I build it?

---

### 388

> **They ask:** In the duel Hector should give up when he has less than 30 hit points, and become an ally. In the editor, no programming please.

**Vitruvius:** One condition looks at his hit points, the other makes sure that he still lives.

**1. "He yields"** (Enabled on, Looping off)
- Condition: Object HP: Quantity 30, Unit your Knight, Comparison Less
- Condition: Destroy Object: Unit your Knight, Inverted on
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 1, Target Player Player 2
- Effect: Change Diplomacy: Diplomacy State Ally, Source Player Player 2, Target Player Player 1
- Effect: Send Chat: Source Player Player 1, Message "Enough! I yield."

The stance must be changed twice, once for each side: the effect works in one direction only. A very strong blow can still kill him before the next second; give him more hit points if that happens.

---

### 389

> **They ask:** How do I make the attacks stop after 6 waves and then end the game? 5 woad raiders per wave, 120 seconds apart. I use AoE2ScenarioParser.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

waves = tm.add_variable("WAVES").variable_id

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=120)
wave.new_condition.variable_value(variable=waves, comparison=Comparison.LESS, quantity=6)
for i in range(5):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.WOAD_RAIDER.ID, source_player=PlayerId.TWO, location_x=68 + i % 3, location_y=68 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
wave.new_effect.change_variable(variable=waves, operation=Operation.ADD, quantity=1)

win = tm.add_trigger("All waves beaten")
win.new_condition.variable_value(variable=waves, comparison=Comparison.EQUAL, quantity=6)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 390

> **They ask:** The wave comes once and then never again.
>
> **1. "Wave"** (Enabled on, Looping off)
> - Condition: Timer: Timer 60 seconds
> - Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

**Vitruvius:** The trigger does not loop. After its work it switches itself off. Turn `Looping` on:

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Effect: Create Object: Object Spearman, Source Player Player 2, Location 50, 50

The timer then begins anew each time.

---

### 391

> **They ask:** The player has to bring his trade cart to the camp and gets 300 gold for it. If the trade cart dies, he loses. With Python, please.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

hero = next(u for u in scenario.unit_manager.get_player_units(PlayerId.ONE) if u.unit_const == UnitInfo.TRADE_CART_EMPTY.ID)

goal = tm.add_trigger("Reach the place", description="Bring the trade cart to the camp.", short_description="Bring the trade cart to the camp.",
                      display_as_objective=True, display_on_screen=True)
goal.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=8, area_y1=38, area_x2=12, area_y2=42)
goal.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=300)
goal.new_effect.send_chat(source_player=PlayerId.ONE, message="You have arrived. 300 gold for you.")

lost = tm.add_trigger("The trade cart is dead")
lost.new_condition.destroy_object(unit_object=hero.reference_id)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

`Bring Object To Area` needs one certain unit, standing on the map already. So place the trade cart first. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 392

> **They ask:** When do I use the effect "Count Units Into Variable"?

**Vitruvius:** `Count Units Into Variable` counts units and writes the number into a variable.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.count_units_into_variable(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.ONE, variable2=score.variable_id)
```

---

### 393

> **They ask:** tribute trigger effect, what is it for

**Vitruvius:** `Tribute` sends resources from one player to another. A negative number turns the direction round.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.GOLD_STORAGE, quantity=100)
```

---

### 394

> **They ask:** A gate should open only if the player pays 300 wood. He should be asked first. I use AoE2ScenarioParser.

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
ask.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.WOOD_STORAGE, quantity=300)
ask.new_effect.create_decision(decision_id=1, message="The gate opens for 300 wood.", message_option1="Pay", message_option2="Turn back")

paid = tm.add_trigger("Paid")
paid.new_condition.decision_triggered(decision_id=1, decision_option=DecisionOption.Option1)
paid.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.WOOD_STORAGE, quantity=300)
paid.new_effect.unlock_gate(selected_object_ids=gate.reference_id)
```

The question comes once. Who turns back is not asked again; if you want that, let another trigger switch "Ask" on once more. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 395

> **They ask:** How do I count how long a player holds an area? He needs 5 soldiers there for 90 seconds without a break. In the editor, no programming please.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

You need the variable SECONDS.

**1. "Hill held"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the hill for 90 seconds."
- Short Description: "Hill held: <SECONDS> of 90 seconds"
- Condition: Variable Value: Quantity 90, Variable SECONDS, Comparison Larger Or Equal
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Count"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 5, Source Player Player 1, Area from 36, 36 to 44, 44, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable SECONDS

**3. "Hill left"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 5, Source Player Player 1, Area from 36, 36 to 44, 44, Object Type Military, Inverted on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SECONDS

Writing `<SECONDS>` in the short description shows the player the value of the variable.

---

### 396

> **They ask:** What parameters can I give `new_effect.load_key_value`?

**Vitruvius:** For the effect Load Key Value, `new_effect.load_key_value` takes: `variable`, `message`, `quantity`.

Fill in only those you need, always by name.

---

### 397

> **They ask:** I need enemy waves: knights, 6 at a time, 45 sec between them I use AoE2ScenarioParser.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 45, 90, 135 seconds, and so on.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
for i in range(6):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=70 + i % 3, location_y=40 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                            location_x=40, location_y=40, area_x1=68, area_y1=38, area_x2=74, area_y2=44)
```

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 398

> **They ask:** What parameters can I give `new_effect.stop_object`?

**Vitruvius:** For the effect Stop Object, `new_effect.stop_object` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 399

> **They ask:** When do I use the condition "Diplomacy State"?

**Vitruvius:** `Diplomacy State` looks how one player stands toward another, in that one direction.

---

### 400

> **They ask:** Which fields does `change_object_hp` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Change Object HP, `new_effect.change_object_hp` takes: `quantity`, `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `operation`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 401

> **They ask:** How do I show a changing score on the screen?

**Vitruvius:** Write the name of a variable in angle brackets into the short description, such as `Points: <SCORE>`, and switch on "Display on Screen".

Put it into the trigger that ends the game, whose condition is that the score is high enough. Until then the line stands there and counts.

---

### 402

> **They ask:** new_effect.display_instructions: what are the exact parameter names?

**Vitruvius:** For the effect Display Instructions, `new_effect.display_instructions` takes: `object_list_unit_id`, `source_player`, `string_id`, `display_time`, `instruction_panel_position`, `play_sound`, `message`, `sound_name`, `use_tag_color_for_icon`.

Fill in only those you need, always by name.

---

### 403

> **They ask:** Quest: gather 1000 gold, give it away, and get Wheelbarrow for it. With Python, please.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his gold must begin again.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute

quest = tm.add_trigger("The gift", description="Gather 1000 gold for the king.", short_description="Gather 1000 gold.",
                       display_as_objective=True, display_on_screen=True)
quest.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.GOLD_STORAGE, quantity=1000)
quest.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.GAIA, tribute_list=Attribute.GOLD_STORAGE, quantity=1000)
quest.new_effect.research_technology(source_player=PlayerId.ONE, technology=TechInfo.WHEELBARROW.ID)
quest.new_effect.send_chat(source_player=PlayerId.ONE, message="The king thanks you and teaches your people Wheelbarrow.")
```

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Wheelbarrow, switch on `Force Technology` in the effect. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 404

> **They ask:** I want a survival mission: whoever still has his Town Center after 10 minutes wins. With a countdown on the screen. Write it in Python.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=10, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Hold out: <TIMER>")

win = tm.add_trigger("Survive", description="Hold the city for 10 minutes.", short_description="Hold the city.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.display_timer_triggered(timer_id=1)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

lost = tm.add_trigger("Lost")
lost.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

A player without any Town Center at the start would lose in the first second. Place one before you test. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 405

> **They ask:** new_effect.display_timer: what are the exact parameter names?

**Vitruvius:** For the effect Display Timer, `new_effect.display_timer` takes: `string_id`, `display_time`, `time_unit`, `timer`, `reset_timer`, `message`.

Fill in only those you need, always by name.

---

### 406

> **They ask:** When do I use the condition "Object Attacked"?

**Vitruvius:** `Object Attacked` is true when units of the kind you name have been attacked.

---

### 407

> **They ask:** Should I use `acknowledge_ai_signal` in my scenario?

**Vitruvius:** No, it is outdated. It can throw players out of step with each other, in games and in recordings. Take `acknowledge_multiplayer_ai_signal` instead.

---

### 408

> **They ask:** What parameters can I give `new_effect.change_ownership`?

**Vitruvius:** For the effect Change Ownership, `new_effect.change_ownership` takes: `object_list_unit_id`, `source_player`, `target_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `flash_object`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 409

> **They ask:** What does the effect Change Object Stance do in the scenario editor?

**Vitruvius:** `Change Object Stance` sets how units behave: aggressive, defensive, stand ground or no attack.

---

### 410

> **They ask:** What does the option "Make Header" do?

**Vitruvius:** It shows the short description of this trigger in larger letters. "Display on Screen" must be on as well.

Use it for one line, such as the name of the chapter, and leave the objectives below it in normal size. If everything is a heading, nothing is.

---

### 411

> **They ask:** Which fields does `replace_object` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Replace Object, `new_effect.replace_object` takes: `object_list_unit_id`, `source_player`, `target_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `object_list_unit_id_2`, `selected_object_ids`, `facet2`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 412

> **They ask:** How do I make a short dialogue at the beginning? A king speaks three lines. Write it in Python.

**Vitruvius:** Each line is a trigger of its own, 10 seconds after the one before.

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
    say.new_condition.timer(timer=3 + number * 10)
    say.new_effect.display_instructions(object_list_unit_id=UnitInfo.KING.ID, source_player=PlayerId.ONE, display_time=9,
                                        instruction_panel_position=PanelLocation.TOP, play_sound=True, message=text)
```

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 413

> **They ask:** If I collect 1500 stone, it should be taken from me and I get the technology Wheelbarrow. In the editor, no programming please.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his stone must begin again.

**1. "The gift"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Gather 1500 stone for the king."
- Short Description: "Gather 1500 stone."
- Condition: Accumulate Attribute: Quantity 1500, Resource Stone, Source Player Player 1
- Effect: Tribute: Quantity 1500, Resource Stone, Source Player Player 1, Target Player Gaia
- Effect: Research Technology: Source Player Player 1, Technology Wheelbarrow, Force Research Technology 0
- Effect: Send Chat: Source Player Player 1, Message "The king thanks you and teaches your people Wheelbarrow."

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Wheelbarrow, switch on `Force Technology` in the effect.

---

### 414

> **They ask:** When do I use the effect "Change Player Color"?

**Vitruvius:** `Change Player Color` changes the colour of a player.

---

### 415

> **They ask:** The raid after 120 seconds should depend on the difficulty: 3 knights on Standard, 6 on Moderate, 10 on Hard. I use AoE2ScenarioParser.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DifficultyLevel
from AoE2ScenarioParser.datasets.units import UnitInfo

for level, soldiers in ((DifficultyLevel.STANDARD, 3), (DifficultyLevel.MODERATE, 6), (DifficultyLevel.HARD, 10)):
    raid = tm.add_trigger(f"Raid {level.name}")
    raid.new_condition.difficulty_level(quantity=level)
    raid.new_condition.timer(timer=120)
    for i in range(soldiers):
        raid.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.TWO, location_x=60 + i % 4, location_y=60 + i // 4)
```

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 416

> **They ask:** Should I use `object_selected` in my scenario?

**Vitruvius:** No, it is outdated. It can throw players out of step with each other in a game over the network. Take `object_selected_multiplayer` instead.

---

### 417

> **They ask:** How do I send endless waves, 6 spearmen each time, one every 180 seconds?

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 180, 360, 540 seconds, and so on.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 180 seconds
- Effect, 6 times: Create Object: Object Spearman, Source Player Player 2, each on its own tile: 40, 70; 41, 70; 42, 70; 40, 71; 41, 71; 42, 71
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Area from 38, 68 to 44, 74, Object Type Military

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear.

---

### 418

> **They ask:** damage object trigger effect, what is it for

**Vitruvius:** `Damage Object` takes hit points from units. A negative number adds them, even beyond the usual most.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.damage_object(selected_object_ids=hero.reference_id, quantity=20)
```

---

### 419

> **They ask:** King of the hill: hold the hill with 10 soldiers for 60 seconds and you win. If you leave, it starts again. Write it in Python.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation

seconds = tm.add_variable("SECONDS").variable_id
hill = dict(area_x1=36, area_y1=36, area_x2=44, area_y2=44)

win = tm.add_trigger("Hill held", description="Hold the hill for 60 seconds.", short_description="Hill held: <SECONDS> of 60 seconds",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.variable_value(variable=seconds, comparison=Comparison.LARGER_OR_EQUAL, quantity=60)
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

### 420

> **They ask:** What parameters can I give `new_effect.change_view`?

**Vitruvius:** For the effect Change View, `new_effect.change_view` takes: `quantity`, `source_player`, `location_x`, `location_y`, `scroll`.

Fill in only those you need, always by name.

---

### 421

> **They ask:** Explain the trigger effect Disable Unit Attackable.

**Vitruvius:** `Disable Unit Attackable` makes units that are not attacked, neither by themselves nor by a right click.

---

### 422

> **They ask:** Should I use `object_not_visible` in my scenario?

**Vitruvius:** No, it is outdated. It does not work reliably. Use the new one with `inverted` switched on. The new one is `object_visible_multiplayer`.

---

### 423

> **They ask:** What parameters can I give `new_effect.create_object`?

**Vitruvius:** For the effect Create Object, `new_effect.create_object` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `facet`, `disable_sound`.

Fill in only those you need, always by name.

---

### 424

> **They ask:** chance trigger condition, what is it for

**Vitruvius:** `Chance` rolls the dice: with 25 it is true in a quarter of the looks. In a trigger that waits, it is rolled again every second, so sooner or later it comes true.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.chance(quantity=25)
```

---

### 425

> **They ask:** The player has 25 minutes to destroy the enemy Town Center. Show the time, and let him lose if he is late. I work in the scenario editor.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

**1. "Raze it"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Destroy the Town Center within 25 minutes."
- Short Description: "Destroy the Town Center."
- Condition: Destroy Object: Unit your Town Center
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 25, Time Unit Minutes, Timer 1, Message "Time left: <TIMER>"

**3. "Too late"** (Enabled on, Looping off)
- Condition: Timer: Timer 1500 seconds
- Effect: Declare Victory: Source Player Player 1, Enabled off

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 25 minutes, 1500 seconds.

---

### 426

> **They ask:** change object visibility trigger effect, what is it for

**Vitruvius:** `Change Object Visibility` changes whether a certain player can see units.

---

### 427

> **They ask:** What parameters can I give `new_effect.count_units_into_variable`?

**Vitruvius:** For the effect Count Units Into Variable, `new_effect.count_units_into_variable` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `variable2`.

Fill in only those you need, always by name. The four `area_` fields go together.

---

### 428

> **They ask:** Quest: gather 800 stone, give it away, and get Wheelbarrow for it.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his stone must begin again.

**1. "The gift"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Gather 800 stone for the king."
- Short Description: "Gather 800 stone."
- Condition: Accumulate Attribute: Quantity 800, Resource Stone, Source Player Player 1
- Effect: Tribute: Quantity 800, Resource Stone, Source Player Player 1, Target Player Gaia
- Effect: Research Technology: Source Player Player 1, Technology Wheelbarrow, Force Research Technology 0
- Effect: Send Chat: Source Player Player 1, Message "The king thanks you and teaches your people Wheelbarrow."

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Wheelbarrow, switch on `Force Technology` in the effect.

---

[Back to the list](README.md)
