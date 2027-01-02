# scenario_v1, page 4 of 5

### 262

> **They ask:** new_effect.patrol: what are the exact parameter names?

**Vitruvius:** For the effect Patrol, `new_effect.patrol` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 263

> **They ask:** How do I count how long a player holds an area? He needs 10 soldiers there for 120 seconds without a break. With Python, please.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation

seconds = tm.add_variable("SECONDS").variable_id
hill = dict(area_x1=36, area_y1=36, area_x2=44, area_y2=44)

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

### 264

> **They ask:** 5 waves of 4 archers, one every 120 seconds, and when the last is beaten I win. With Python, please.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

waves = tm.add_variable("WAVES").variable_id

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=120)
wave.new_condition.variable_value(variable=waves, comparison=Comparison.LESS, quantity=5)
for i in range(4):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.TWO, location_x=40 + i % 3, location_y=70 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
wave.new_effect.change_variable(variable=waves, operation=Operation.ADD, quantity=1)

win = tm.add_trigger("All waves beaten")
win.new_condition.variable_value(variable=waves, comparison=Comparison.EQUAL, quantity=5)
win.new_condition.own_fewer_objects(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, quantity=0)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 265

> **They ask:** change civilization name trigger effect, what is it for

**Vitruvius:** `Change Civilization Name` changes the civilization name that is shown for a player.

---

### 266

> **They ask:** Which fields does `deactivate_trigger` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Deactivate Trigger, `new_effect.deactivate_trigger` takes: `trigger_id`.

Fill in only those you need, always by name.

---

### 267

> **They ask:** How do I let the player make a choice in my scenario?

**Vitruvius:** With `Create Decision`. It shows a question with two answers and has a number. Two further triggers wait with `Decision Triggered` for that same number, one for each answer.

Make the choice matter later, not only at once. Write it into a variable, and let something ten minutes on depend on it. A choice that changes nothing is only a button.

---

### 268

> **They ask:** Explain the trigger condition And.

**Vitruvius:** `And` joins the condition directly above and the one directly below. It binds more tightly than `Or`.

In Python, with AoE2ScenarioParser:

```python
trigger.new_condition.and_()
```

It has no fields to fill in.

---

### 269

> **They ask:** Explain the trigger condition Victory Timer.

**Vitruvius:** `Victory Timer` compares one of the victory clocks, such as that of a Wonder, with a number of seconds.

---

### 270

> **They ask:** Kill Object was meant for the bandits in the village. Now every soldier of player 2 on the map is dead.
>
> **1. "Strike"** (Enabled on, Looping off)
> - Condition: Timer: Timer 5 seconds
> - Effect: Kill Object: Source Player Player 2, Object Type Military

**Vitruvius:** Without an area, an effect reaches the whole map. Draw one around the village:

**1. "Strike"** (Enabled on, Looping off)
- Condition: Timer: Timer 5 seconds
- Effect: Kill Object: Source Player Player 2, Area from 46, 46 to 54, 54, Object Type Military

This is true of nearly all effects on units. Before you test, ask of each one: whom does it touch, and where?

---

### 271

> **They ask:** How do I count how long a player holds an area? He needs 1 soldier there for 60 seconds without a break.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

You need the variable SECONDS.

**1. "Hill held"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the hill for 60 seconds."
- Short Description: "Hill held: <SECONDS> of 60 seconds"
- Condition: Variable Value: Quantity 60, Variable SECONDS, Comparison Larger Or Equal
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Count"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable SECONDS

**3. "Hill left"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 26, 46 to 34, 54, Object Type Military, Inverted on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SECONDS

Writing `<SECONDS>` in the short description shows the player the value of the variable.

---

### 272

> **They ask:** What does the effect Set Player Visibility do in the scenario editor?

**Vitruvius:** `Set Player Visibility` sets what one player sees of another.

---

### 273

> **They ask:** Which fields does `lock_gate` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Lock Gate, `new_effect.lock_gate` takes: `selected_object_ids`.

Fill in only those you need, always by name.

---

### 274

> **They ask:** display timer trigger effect, what is it for

**Vitruvius:** `Display Timer` shows a clock that runs down. Write `<TIMER>` in the text where the time should stand.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.display_timer(timer=1, display_time=10, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Time left: <TIMER>")
```

---

### 275

> **They ask:** I set player 1 to ally with player 2, but his soldiers still attack me.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState
>
> peace = tm.add_trigger("Peace")
> peace.new_condition.timer(timer=10)
> peace.new_effect.change_diplomacy(source_player=PlayerId.ONE, target_player=PlayerId.TWO, diplomacy=DiplomacyState.ALLY)
> ```

**Vitruvius:** Friendship has two directions, and the effect sets only one. You love him; he does not yet love you. Add the other:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState

peace = tm.add_trigger("Peace")
peace.new_condition.timer(timer=10)
peace.new_effect.change_diplomacy(source_player=PlayerId.ONE, target_player=PlayerId.TWO, diplomacy=DiplomacyState.ALLY)
peace.new_effect.change_diplomacy(source_player=PlayerId.TWO, target_player=PlayerId.ONE, diplomacy=DiplomacyState.ALLY)
```

The same holds for war.

---

### 276

> **They ask:** What parameters can I give `new_effect.disable_unit_targeting`?

**Vitruvius:** For the effect Disable Unit Targeting, `new_effect.disable_unit_targeting` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 277

> **They ask:** Every 90 seconds 6 militia of player 2 should attack. Write it in Python.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 90, 180, 270 seconds, and so on.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=90)
for i in range(6):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.TWO, location_x=12 + i % 3, location_y=12 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                            location_x=40, location_y=40, area_x1=10, area_y1=10, area_x2=16, area_y2=16)
```

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 278

> **They ask:** triggers or XS, when should I use which?

**Vitruvius:** Triggers for what happens **once or to certain units**: an ambush, a speech, a gate, an ending. XS for what must be **reckoned**: a score with bonuses, a wave that grows with the time, a list.

They work together by variables. XS writes a number with `xsSetTriggerVariable`, and a trigger waits for it with `Variable Value`. If you have copied a trigger twenty times and changed one number in each, that is the moment for XS, or for a loop in Python.

---

### 279

> **They ask:** Hundreds of spearmen appear, one more every second! I wanted one group.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> guard = tm.add_trigger("Guard", looping=True)
> guard.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
> ```

**Vitruvius:** It loops and has no condition, so it is true every second. Turn `Looping` off:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo

guard = tm.add_trigger("Guard")
guard.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)
```

A looping trigger needs a condition that is not always true, such as a timer.

---

### 280

> **They ask:** When do I use the effect "Change Technology Research Time"?

**Vitruvius:** `Change Technology Research Time` changes how long a technology takes.

---

### 281

> **They ask:** new_effect.research_technology: what are the exact parameter names?

**Vitruvius:** For the effect Research Technology, `new_effect.research_technology` takes: `source_player`, `technology`, `force_research_technology`.

Fill in only those you need, always by name.

---

### 282

> **They ask:** I put ten soldiers on a Teleport Object effect and only one arrived.

**Vitruvius:** The game looks whether the tile is free. When the first stands there, it is not, and the others stay at home.

Send them one by one, each to a tile of its own, or let them vanish with `Remove Object` and create new ones on the other side. The second way is easier, but the new ones have full hit points and no memory of the battle.

---

### 283

> **They ask:** task object trigger effect, what is it for

**Vitruvius:** `Task Object` gives units an order, such as moving, guarding, garrisoning or attacking, at a place or toward another unit.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.task_object(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40, action_type=ActionType.MOVE)
```

---

### 284

> **They ask:** I have the scenario "The Geese of Juno", which ends with `store_key_value(variable=eaten, message="geese")`: 1 if the geese were spared, 2 if they were eaten. Now the second part please: Brennus weighs the gold, and Camillus comes. It should remember whether I ate the geese.

**Vitruvius:** *Vae victis*, woe to the conquered: so Brennus spoke, and threw his sword upon the scales. Let us see how long he laughs.

**How it goes**
1. The ransom of 1000 gold is taken. Then comes the demand for 300 more, and a question: pay, or refuse?
2. Who pays must gather the rest, and has peace until Camillus arrives after four minutes. Who refuses has war at once.
3. Camillus brings ten legionaries. If the geese lived, six centurions come as well.
4. Kill Brennus, and Rome is free. Lose the Town Center, and she is not.

`vae_victis.py`:

> *[File of 8,396 characters, whole in the lesson itself.]*

**The memory.** The first scenario stored a number under the name `geese`, and the trigger "Memory" reads it. That works only when both are played as one campaign. Played alone, the second believes that the geese live, so that you can test it.

I have played the triggers outside the game on all paths. Look in the game whether the Gauls find their way to your town, and whether four minutes are long enough to be afraid.

---

### 285

> **They ask:** When do I use the condition "Player Defeated"?

**Vitruvius:** `Player Defeated` is true when a player is out of the game.

---

### 286

> **They ask:** In the duel the champion should give up when he has less than 40 hit points, and become an ally. I use AoE2ScenarioParser.

**Vitruvius:** One condition looks at his hit points, the other makes sure that he still lives.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, DiplomacyState
from AoE2ScenarioParser.datasets.units import UnitInfo

foe = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == UnitInfo.KNIGHT.ID)

yields = tm.add_trigger("He yields")
yields.new_condition.object_hp(unit_object=foe.reference_id, comparison=Comparison.LESS, quantity=40)
yields.new_condition.destroy_object(unit_object=foe.reference_id, inverted=True)
for a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):
    yields.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ALLY)
yields.new_effect.send_chat(source_player=PlayerId.ONE, message="Enough! I yield.")
```

The stance must be changed twice, once for each side: the effect works in one direction only. A very strong blow can still kill him before the next second; give him more hit points if that happens. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 287

> **They ask:** new_effect.play_sound: what are the exact parameter names?

**Vitruvius:** For the effect Play Sound, `new_effect.play_sound` takes: `source_player`, `location_x`, `location_y`, `location_object_reference`, `global_sound`, `sound_name`.

Fill in only those you need, always by name.

---

### 288

> **They ask:** How do I give a losing player reinforcements? 10 legionaries when he is down to 3 soldiers, after 120 seconds at the earliest.

**Vitruvius:** `Own Fewer Objects` means "at most": with 3, it is true at 3 soldiers as well as at none.

**1. "Relief"** (Enabled on, Looping off)
- Condition: Timer: Timer 120 seconds
- Condition: Own Fewer Objects: Quantity 3, Source Player Player 1, Object Type Military
- Effect, 10 times: Create Object: Object Legionary, Source Player Player 1, each on its own tile: 70, 40; 71, 40; 72, 40; 70, 41; 71, 41; 72, 41; 70, 42; 71, 42; 72, 42; 70, 43
- Effect: Change View: Quantity 2, Source Player Player 1, Location 70, 40
- Effect: Send Chat: Source Player Player 1, Message "Help has come!"

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once.

---

### 289

> **They ask:** change research location trigger effect, what is it for

**Vitruvius:** `Change Research Location` moves a technology to another building.

---

### 290

> **They ask:** play sound trigger effect, what is it for

**Vitruvius:** `Play Sound` plays a sound for a player, everywhere or at one place.

---

### 291

> **They ask:** When do I use the effect "Change Object HP"?

**Vitruvius:** `Change Object HP` changes the hit points of units. Above 32768 they die of it.

---

### 292

> **They ask:** Which fields does `units_garrisoned` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Units Garrisoned, `new_condition.units_garrisoned` takes: `quantity`, `unit_object`, `inverted`.

Fill in only those you need, always by name.

---

### 293

> **They ask:** What parameters can I give `new_condition.compare_variables`?

**Vitruvius:** For the condition Compare Variables, `new_condition.compare_variables` takes: `inverted`, `variable`, `comparison`, `variable2`.

Fill in only those you need, always by name.

---

### 294

> **They ask:** new_effect.disable_object_deletion: what are the exact parameter names?

**Vitruvius:** For the effect Disable Object Deletion, `new_effect.disable_object_deletion` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 295

> **They ask:** I want a survival mission: whoever still has his Town Center after 20 minutes wins. With a countdown on the screen.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

**1. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 20, Time Unit Minutes, Timer 1, Message "Hold out: <TIMER>"

**2. "Survive"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold your Town Center for 20 minutes."
- Short Description: "Hold your Town Center."
- Condition: Display Timer Triggered: Timer 1
- Effect: Declare Victory: Source Player Player 1, Enabled on

**3. "Lost"** (Enabled on, Looping off)
- Condition: Own Fewer Objects: Quantity 0, Object Town Center, Source Player Player 1
- Effect: Declare Victory: Source Player Player 1, Enabled off

A player without any Town Center at the start would lose in the first second. Place one before you test.

---

### 296

> **They ask:** Which fields does `bring_object_to_object` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Bring Object To Object, `new_condition.bring_object_to_object` takes: `unit_object`, `next_object`, `inverted`.

Fill in only those you need, always by name.

---

### 297

> **They ask:** I made a trigger that should answer when another one is done, but it never runs.
>
> **1. "First"** (Enabled on, Looping off)
> - Condition: Timer: Timer 20 seconds
> - Effect: Send Chat: Source Player Player 1, Message "Who goes there?"
>
> **2. "Second"** (Enabled **off**, Looping off)
> - Condition: Timer: Timer 5 seconds
> - Effect: Send Chat: Source Player Player 1, Message "A friend."

**Vitruvius:** "Second" begins switched off, which is right, but nobody switches it on. Add one effect to "First":

**1. "First"** (Enabled on, Looping off)
- Condition: Timer: Timer 20 seconds
- Effect: Send Chat: Source Player Player 1, Message "Who goes there?"
- Effect: Activate Trigger: Trigger "Second"

**2. "Second"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 5 seconds
- Effect: Send Chat: Source Player Player 1, Message "A friend."

When a trigger sleeps for ever, look first whether any `Activate Trigger` names it.

---

### 298

> **They ask:** Once a minute the player gets a new soldier if he has none. But when his last one falls after two minutes, the new one comes at once, not at the end of the minute.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
> from AoE2ScenarioParser.datasets.units import UnitInfo
>
> levy = tm.add_trigger("Levy", looping=True)
> levy.new_condition.timer(timer=60)
> levy.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=0)
> levy.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.ONE, location_x=40, location_y=40)
> ```

**Vitruvius:** The timer begins anew only when the **whole** trigger has run. As long as he had soldiers it did not run, so its minute was over long ago and waited for the other condition. Make a clock of its own. Every minute it wakes the levy, and "Close" below puts the levy to sleep again in the same second:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

clock = tm.add_trigger("Clock", looping=True)
levy = tm.add_trigger("Levy", enabled=False)
close = tm.add_trigger("Close", enabled=False)

clock.new_condition.timer(timer=60)
clock.new_effect.activate_trigger(trigger_id=levy.trigger_id)
clock.new_effect.activate_trigger(trigger_id=close.trigger_id)
close.new_effect.deactivate_trigger(trigger_id=levy.trigger_id)

levy.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=0)
levy.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.ONE, location_x=40, location_y=40)
```

The order matters: first "Clock", then "Levy", then "Close". So the levy looks exactly once a minute.

---

### 299

> **They ask:** When do I use the effect "Unload"?

**Vitruvius:** `Unload` lets units that carry others set them down at a place.

---

### 300

> **They ask:** countdown of 10 minutes, survive = win, town center gone = lose With Python, please.

**Vitruvius:** The clock on the screen has a number, here 1, and the victory asks whether this very clock has run out. So the time is written only once.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

clock = tm.add_trigger("Clock")
clock.new_effect.display_timer(timer=1, display_time=10, time_unit=TimeUnit.MINUTES, reset_timer=True, message="Hold out: <TIMER>")

win = tm.add_trigger("Survive", description="Hold your Town Center for 10 minutes.", short_description="Hold your Town Center.",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.display_timer_triggered(timer_id=1)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

lost = tm.add_trigger("Lost")
lost.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=BuildingInfo.TOWN_CENTER.ID, quantity=0)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

A player without any Town Center at the start would lose in the first second. Place one before you test. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 301

> **They ask:** The raid after 180 seconds should depend on the difficulty: 4 long swordsmen on Standard, 7 on Moderate, 12 on Hard. Write it in Python.

**Vitruvius:** One trigger for each level. Only the one whose level was chosen ever finds its condition true.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import DifficultyLevel
from AoE2ScenarioParser.datasets.units import UnitInfo

for level, soldiers in ((DifficultyLevel.STANDARD, 4), (DifficultyLevel.MODERATE, 7), (DifficultyLevel.HARD, 12)):
    raid = tm.add_trigger(f"Raid {level.name}")
    raid.new_condition.difficulty_level(quantity=level)
    raid.new_condition.timer(timer=180)
    for i in range(soldiers):
        raid.new_effect.create_object(object_list_unit_id=UnitInfo.LONG_SWORDSMAN.ID, source_player=PlayerId.TWO, location_x=60 + i % 4, location_y=60 + i // 4)
```

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 302

> **They ask:** How do I use OR in a trigger? Attack after 480 sec OR when 8 soldiers are in the area. I work in the scenario editor.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

**1. "Alarm"** (Enabled on, Looping off)
- Condition: Timer: Timer 480 seconds
- Condition: Or
- Condition: Objects In Area: Quantity 8, Source Player Player 1, Area from 35, 35 to 45, 45, Object Type Military
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "The garrison has seen you!"

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C.

---

### 303

> **They ask:** Which fields does `modify_variable_by_variable` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Modify Variable By Variable, `new_effect.modify_variable_by_variable` takes: `variable`, `operation`, `variable2`.

Fill in only those you need, always by name.

---

### 304

> **They ask:** How do I make a short dialogue at the beginning? A centurion speaks three lines.

**Vitruvius:** Each line is a trigger of its own, 10 seconds after the one before.

**1. "Line 1"** (Enabled on, Looping off)
- Condition: Timer: Timer 3 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 9, Panel Top, Play Sound on, Message "The enemy is beyond the river."

**2. "Line 2"** (Enabled on, Looping off)
- Condition: Timer: Timer 13 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 9, Panel Top, Play Sound on, Message "We are few, and the bridge is ours."

**3. "Line 3"** (Enabled on, Looping off)
- Condition: Timer: Timer 23 seconds
- Effect: Display Instructions: Object Centurion, Source Player Player 1, Display Time 9, Panel Top, Play Sound on, Message "Hold it until the sun is high."

They all use the same panel, and a panel shows one text at a time. That is why each line leaves a second before the next begins.

---

### 305

> **They ask:** 5 waves of 5 legionaries, one every 120 seconds, and when the last is beaten I win.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

You need the variable WAVES.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 120 seconds
- Condition: Variable Value: Quantity 5, Variable WAVES, Comparison Less
- Effect, 5 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 40, 10; 41, 10; 42, 10; 40, 11; 41, 11
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable WAVES

**2. "All waves beaten"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 5, Variable WAVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come.

---

### 306

> **They ask:** change object speed trigger effect, what is it for

**Vitruvius:** `Change Object Speed` sets how fast units move, at most 4.5.

---

### 307

> **They ask:** How do I give a losing player reinforcements? 5 militia when he is down to 8 soldiers, after 120 seconds at the earliest. With Python, please.

**Vitruvius:** `Own Fewer Objects` means "at most": with 8, it is true at 8 soldiers as well as at none.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

relief = tm.add_trigger("Relief")
relief.new_condition.timer(timer=120)
relief.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=8)
for i in range(5):
    relief.new_effect.create_object(object_list_unit_id=UnitInfo.MILITIA.ID, source_player=PlayerId.ONE, location_x=68 + i % 3, location_y=68 + i // 3)
relief.new_effect.change_view(source_player=PlayerId.ONE, location_x=68, location_y=68, scroll=True, quantity=2)
relief.new_effect.send_chat(source_player=PlayerId.ONE, message="Help has come!")
```

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 308

> **They ask:** How do I count how long a player holds an area? He needs 3 soldiers there for 90 seconds without a break. Write it in Python.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Comparison, ObjectType, Operation

seconds = tm.add_variable("SECONDS").variable_id
hill = dict(area_x1=26, area_y1=46, area_x2=34, area_y2=54)

win = tm.add_trigger("Hill held", description="Hold the hill for 90 seconds.", short_description="Hill held: <SECONDS> of 90 seconds",
                     display_as_objective=True, display_on_screen=True)
win.new_condition.variable_value(variable=seconds, comparison=Comparison.LARGER_OR_EQUAL, quantity=90)
win.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)

count = tm.add_trigger("Count", looping=True)
count.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=3, **hill)
count.new_effect.change_variable(variable=seconds, operation=Operation.ADD, quantity=1)

left = tm.add_trigger("Hill left", looping=True)
left.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=3, inverted=True, **hill)
left.new_effect.change_variable(variable=seconds, operation=Operation.SET, quantity=0)
```

Writing `<SECONDS>` in the short description shows the player the value of the variable. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 309

> **They ask:** How do I send endless waves, 8 legionaries each time, one every 45 seconds? With Python, please.

**Vitruvius:** One trigger that loops is enough. A timer in a looping trigger begins anew each time, so the waves come after 45, 90, 135 seconds, and so on.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

wave = tm.add_trigger("Wave", looping=True)
wave.new_condition.timer(timer=45)
for i in range(8):
    wave.new_effect.create_object(object_list_unit_id=UnitInfo.LEGIONARY.ID, source_player=PlayerId.TWO, location_x=40 + i % 3, location_y=10 + i // 3)
wave.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                            location_x=40, location_y=40, area_x1=38, area_y1=8, area_x2=44, area_y2=14)
```

The last effect gives the order to those who stand at the gathering place, and to no one else. Without it they stay where they appear. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 310

> **They ask:** After I talk to the king the attack should come 30 seconds later, but it comes at once.
>
> **1. "Attack"** (Enabled on, Looping off)
> - Condition: Decision Triggered: Decision ID 1, Option Option 1
> - Condition: Timer: Timer 30 seconds
> - Effect: Create Object: Object Knight, Source Player Player 2, Location 50, 50

**Vitruvius:** The timer counts from the moment when its trigger is switched on, and that was the start of the game. The 30 seconds are long over. Let the talk switch the attack on:

**1. "Attack"** (Enabled **off**, Looping off)
- Condition: Timer: Timer 30 seconds
- Effect: Create Object: Object Knight, Source Player Player 2, Location 50, 50

**2. "Talked"** (Enabled on, Looping off)
- Condition: Decision Triggered: Decision ID 1, Option Option 1
- Effect: Activate Trigger: Trigger "Attack"

Now the 30 seconds begin with the answer.

---

### 311

> **They ask:** new_effect.send_chat: what are the exact parameter names?

**Vitruvius:** For the effect Send Chat, `new_effect.send_chat` takes: `source_player`, `string_id`, `message`, `sound_name`.

Fill in only those you need, always by name.

---

### 312

> **They ask:** If I collect 800 food, it should be taken from me and I get the technology Bloodlines. With Python, please.

**Vitruvius:** `Accumulate Attribute` asks for what the player **has** at this moment, not for what he has gathered in all. Who spends his food must begin again.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.techs import TechInfo
from AoE2ScenarioParser.datasets.trigger_lists import Attribute

quest = tm.add_trigger("The gift", description="Gather 800 food for the king.", short_description="Gather 800 food.",
                       display_as_objective=True, display_on_screen=True)
quest.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.FOOD_STORAGE, quantity=800)
quest.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.GAIA, tribute_list=Attribute.FOOD_STORAGE, quantity=800)
quest.new_effect.research_technology(source_player=PlayerId.ONE, technology=TechInfo.BLOODLINES.ID)
quest.new_effect.send_chat(source_player=PlayerId.ONE, message="The king thanks you and teaches your people Bloodlines.")
```

The tribute goes to Gaia, so that no other player profits from it. If the civilization does not have Bloodlines, switch on `Force Technology` in the effect. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 313

> **They ask:** Explain the trigger effect Change Object Attack.

**Vitruvius:** `Change Object Attack` changes the attack of units in one class. At most 255 in one effect.

---

### 314

> **They ask:** How do I use OR in a trigger? Attack after 300 sec OR when 5 soldiers are in the area. Write it in Python.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

alarm = tm.add_trigger("Alarm")
alarm.new_condition.timer(timer=300)
alarm.new_condition.or_()
alarm.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=5, area_x1=35, area_y1=35, area_x2=45, area_y2=45)
alarm.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
alarm.new_effect.send_chat(source_player=PlayerId.ONE, message="The garrison has seen you!")
```

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 315

> **They ask:** resources for the player every 30 sec but without the annoying tribute sound

**Vitruvius:** Use `Modify Resource` with the operation Add in a looping trigger with a timer of 30 seconds. It is not a tribute, so there is no sound.

There is also an old trick: `Tribute` with a negative number from the player to Gaia. That gives him the resource silently too, but whoever reads your triggers later will scratch his head.

---

### 316

> **They ask:** Kill Object was meant for the bandits in the village. Now every soldier of player 2 on the map is dead.
>
> ```python
> from AoE2ScenarioParser.datasets.players import PlayerId
> from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
>
> strike = tm.add_trigger("Strike")
> strike.new_condition.timer(timer=5)
> strike.new_effect.kill_object(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY)
> ```

**Vitruvius:** Without an area, an effect reaches the whole map. Draw one around the village:

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

strike = tm.add_trigger("Strike")
strike.new_condition.timer(timer=5)
strike.new_effect.kill_object(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY,
                              area_x1=46, area_y1=46, area_x2=54, area_y2=54)
```

This is true of nearly all effects on units. Before you test, ask of each one: whom does it touch, and where?

---

### 317

> **They ask:** When do I use the effect "Clear Timer"?

**Vitruvius:** `Clear Timer` hides a clock made by `Display Timer`.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.clear_timer(timer=1)
```

---

### 318

> **They ask:** decision triggered trigger condition, what is it for

**Vitruvius:** `Decision Triggered` is true when the player chose this answer to a question made by `Create Decision`. The number must be the same in both.

---

### 319

> **They ask:** How do I make an objective "bring the king to the bridge"? With 100 gold as a reward, and defeat if he dies. Write it in Python.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import Attribute, Operation
from AoE2ScenarioParser.datasets.units import UnitInfo

hero = next(u for u in scenario.unit_manager.get_player_units(PlayerId.ONE) if u.unit_const == UnitInfo.KING.ID)

goal = tm.add_trigger("Reach the place", description="Bring the king to the bridge.", short_description="Bring the king to the bridge.",
                      display_as_objective=True, display_on_screen=True)
goal.new_condition.bring_object_to_area(unit_object=hero.reference_id, area_x1=6, area_y1=36, area_x2=14, area_y2=44)
goal.new_effect.modify_resource(source_player=PlayerId.ONE, tribute_list=Attribute.GOLD_STORAGE, operation=Operation.ADD, quantity=100)
goal.new_effect.send_chat(source_player=PlayerId.ONE, message="You have arrived. 100 gold for you.")

lost = tm.add_trigger("The king is dead")
lost.new_condition.destroy_object(unit_object=hero.reference_id)
lost.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)
```

`Bring Object To Area` needs one certain unit, standing on the map already. So place the king first. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 320

> **They ask:** When do I use the effect "Declare Victory"?

**Vitruvius:** `Declare Victory` ends the game for a player: with `Enabled` he wins, without it he loses.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)
```

---

### 321

> **They ask:** I want to make Thermopylae. How can it be a good scenario if the player has to lose?

**Vitruvius:** By making the defeat the objective. Do not ask "Win?", ask "How long?".

1. A clock counts upward, and a line on the screen shows what the time buys: after five minutes the allies have withdrawn, after ten the fleet is safe, after fifteen Greece is warned.
2. At eight minutes a messenger comes: the path over the mountain is betrayed. A choice: send the allies home, or keep them. Who sends them has fewer men and a better ending.
3. When Leonidas falls, the game ends **as a victory** if the first mark was reached, and the last words depend on how many.

In triggers: one variable for the seconds, three marks, one decision, and one ending for each mark. The player will begin again at once, to hold one minute longer.

---

### 322

> **They ask:** The player has to bring his scout to the old tower and gets 200 gold for it. If the scout dies, he loses. In the editor, no programming please.

**Vitruvius:** The objective is a trigger whose condition is the arrival. When it is met, the game itself strikes it off the list.

**1. "Reach the place"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Bring the scout to the old tower."
- Short Description: "Bring the scout to the old tower."
- Condition: Bring Object To Area: Unit your Scout Cavalry, Area from 8, 8 to 16, 16
- Effect: Modify Resource: Quantity 200, Resource Gold, Source Player Player 1, Operation Add
- Effect: Send Chat: Source Player Player 1, Message "You have arrived. 200 gold for you."

**2. "The scout is dead"** (Enabled on, Looping off)
- Condition: Destroy Object: Unit your Scout Cavalry
- Effect: Declare Victory: Source Player Player 1, Enabled off

`Bring Object To Area` needs one certain unit, standing on the map already. So place the scout first.

---

### 323

> **They ask:** The player has 20 minutes to destroy the enemy monastery. Show the time, and let him lose if he is late.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

**1. "Raze it"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Destroy the monastery within 20 minutes."
- Short Description: "Destroy the monastery."
- Condition: Destroy Object: Unit your Monastery
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Clock"** (Enabled on, Looping off)
- No condition: it runs at once when it is switched on
- Effect: Display Timer: Display Time 20, Time Unit Minutes, Timer 1, Message "Time left: <TIMER>"

**3. "Too late"** (Enabled on, Looping off)
- Condition: Timer: Timer 1200 seconds
- Effect: Declare Victory: Source Player Player 1, Enabled off

The clock on the screen only shows the time; the defeat comes from the timer of the third trigger. Write the same time in both: 20 minutes, 1200 seconds.

---

### 324

> **They ask:** Which fields does `object_visible_multiplayer` have in AoE2ScenarioParser?

**Vitruvius:** For the condition Object Visible Multiplayer, `new_condition.object_visible_multiplayer` takes: `unit_object`, `source_player`, `allow_in_fog`, `inverted`.

Fill in only those you need, always by name.

---

### 325

> **They ask:** Which fields does `store_key_value` have in AoE2ScenarioParser?

**Vitruvius:** For the effect Store Key Value, `new_effect.store_key_value` takes: `variable`, `message`.

Fill in only those you need, always by name.

---

### 326

> **They ask:** The garrison should march after 480 seconds, or earlier if 3 of my soldiers come close. With Python, please.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType

alarm = tm.add_trigger("Alarm")
alarm.new_condition.timer(timer=480)
alarm.new_condition.or_()
alarm.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=3, area_x1=35, area_y1=35, area_x2=45, area_y2=45)
alarm.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=40, location_y=40)
alarm.new_effect.send_chat(source_player=PlayerId.ONE, message="The garrison has seen you!")
```

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 327

> **They ask:** How do I make the attacks stop after 6 waves and then end the game? 4 legionaries per wave, 60 seconds apart. I work in the scenario editor.

**Vitruvius:** A variable counts the waves. The wave looks at it, and the victory looks at it too.

You need the variable WAVES.

**1. "Wave"** (Enabled on, Looping **on**)
- Condition: Timer: Timer 60 seconds
- Condition: Variable Value: Quantity 6, Variable WAVES, Comparison Less
- Effect, 4 times: Create Object: Object Legionary, Source Player Player 2, each on its own tile: 12, 12; 13, 12; 14, 12; 12, 13
- Effect: Attack Move: Source Player Player 2, Location 40, 40, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable WAVES

**2. "All waves beaten"** (Enabled on, Looping off)
- Condition: Variable Value: Quantity 6, Variable WAVES, Comparison Equal
- Condition: Own Fewer Objects: Quantity 0, Source Player Player 2, Object Type Military
- Effect: Declare Victory: Source Player Player 1, Enabled on

The victory needs both conditions. With "player 2 has no soldiers" alone you would win in the first second, before anyone has come.

---

### 328

> **They ask:** How can my second scenario remember what happened in the first?

**Vitruvius:** In a campaign, by a stored number. At the end of the first, write a variable under a name; at the start of the second, read it:

```python
# first scenario, in the trigger that wins
win.new_effect.store_key_value(variable=choice, message="geese")

# second scenario, in a trigger without conditions
start.new_effect.load_key_value(variable=choice, message="geese", quantity=1)
```

The last `quantity` is the value if there is no such name. Both effects work **only when the scenarios are played as a campaign**. Tested alone, the second will always get that value, so choose one with which it can be played.

---

### 329

> **They ask:** new_condition.object_selected_multiplayer: what are the exact parameter names?

**Vitruvius:** For the condition Object Selected Multiplayer, `new_condition.object_selected_multiplayer` takes: `unit_object`, `source_player`, `inverted`.

Fill in only those you need, always by name.

---

### 330

> **They ask:** King of the hill: hold the hill with 1 soldier for 60 seconds and you win. If you leave, it starts again.

**Vitruvius:** Triggers are looked at once a second, so a looping trigger that adds 1 is a clock. A second one sets it back to 0 when the hill is empty.

You need the variable SECONDS.

**1. "Hill held"** (Enabled on, Looping off, Display as objective on, Display on Screen on)
- Description: "Hold the hill for 60 seconds."
- Short Description: "Hill held: <SECONDS> of 60 seconds"
- Condition: Variable Value: Quantity 60, Variable SECONDS, Comparison Larger Or Equal
- Effect: Declare Victory: Source Player Player 1, Enabled on

**2. "Count"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 46, 26 to 54, 34, Object Type Military
- Effect: Change Variable: Quantity 1, Operation Add, Variable SECONDS

**3. "Hill left"** (Enabled on, Looping **on**)
- Condition: Objects In Area: Quantity 1, Source Player Player 1, Area from 46, 26 to 54, 34, Object Type Military, Inverted on
- Effect: Change Variable: Quantity 0, Operation Set, Variable SECONDS

Writing `<SECONDS>` in the short description shows the player the value of the variable.

---

### 331

> **They ask:** The gate should open when the key bearer OR the king is there. It opens only if both are there.
>
> **1. "Open"** (Enabled on, Looping off)
> - Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 34, 34
> - Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 34, 34
> - Effect: Unlock Gate: Units your Gate North To South

**Vitruvius:** Conditions in one trigger must all be true. Put an `Or` between the two:

**1. "Open"** (Enabled on, Looping off)
- Condition: Objects In Area: Quantity 1, Object Monk, Source Player Player 1, Area from 30, 30 to 34, 34
- Condition: Or
- Condition: Objects In Area: Quantity 1, Object King, Source Player Player 1, Area from 30, 30 to 34, 34
- Effect: Unlock Gate: Units your Gate North To South

It joins only the condition above it and the one below.

---

### 332

> **They ask:** When player 1 walks into the valley, 10 spearmen should jump out at him. Write it in Python.

**Vitruvius:** The condition watches a place, and the trigger does not loop, so the trap closes only once.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

trap = tm.add_trigger("Ambush")
trap.new_condition.objects_in_area(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=1, area_x1=47, area_y1=37, area_x2=53, area_y2=43)
for i in range(10):
    trap.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=57 + i % 3, location_y=39 + i // 3)
trap.new_effect.attack_move(source_player=PlayerId.TWO, object_type=ObjectType.MILITARY, location_x=50, location_y=40,
                            area_x1=55, area_y1=37, area_x2=61, area_y2=43)
trap.new_effect.send_chat(source_player=PlayerId.ONE, message="They were waiting for us!")
```

Set the area a little before the spot where the enemies appear, or the player sees them fall from the sky. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 333

> **They ask:** new_effect.activate_trigger: what are the exact parameter names?

**Vitruvius:** For the effect Activate Trigger, `new_effect.activate_trigger` takes: `trigger_id`.

Fill in only those you need, always by name.

---

### 334

> **They ask:** I want the enemy to stand still until I tell him something with triggers.

**Vitruvius:** Then give him an AI that does nothing. In the editor, choose `E3-p2.ai` as his personality. In Python:

```python
scenario.player_manager.players[2].set_immobile_ai()
```

Otherwise his own AI gives the soldiers orders too, and your triggers and he pull at the same rope.

---

### 335

> **They ask:** When do I use the effect "Activate Trigger"?

**Vitruvius:** `Activate Trigger` switches another trigger on. Its timers begin in that moment.

---

### 336

> **They ask:** What is a trigger?

**Vitruvius:** A small rule: **if** something is true, **then** something happens. The "if" are its conditions, the "then" its effects.

For example: if a soldier of player 1 stands on the bridge, then ten enemies appear. Once a second the game looks at all triggers, from top to bottom. A trigger without a condition runs at once. Almost everything that makes a scenario a story is made of these.

---

### 337

> **They ask:** The player has 15 minutes to destroy the enemy tower. Show the time, and let him lose if he is late. Write it in Python.

**Vitruvius:** Three triggers: the victory, the clock that is shown, and the defeat.

```python
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import TimeUnit

target = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == BuildingInfo.WATCH_TOWER.ID)

win = tm.add_trigger("Raze it", description="Destroy the tower within 15 minutes.", short_description="Destroy the tower.",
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

### 338

> **They ask:** How do I use OR in a trigger? Attack after 480 sec OR when 3 soldiers are in the area.

**Vitruvius:** Put the condition `Or` **between** the two others. It joins the one directly above and the one directly below.

**1. "Alarm"** (Enabled on, Looping off)
- Condition: Timer: Timer 480 seconds
- Condition: Or
- Condition: Objects In Area: Quantity 3, Source Player Player 1, Area from 25, 45 to 35, 55, Object Type Military
- Effect: Attack Move: Source Player Player 2, Location 30, 50, Object Type Military
- Effect: Send Chat: Source Player Player 1, Message "The garrison has seen you!"

Without it both would have to be true. If you add a third condition below, without another `Or`, it must hold in any case: "A Or B, C" means (A or B) and C.

---

### 339

> **They ask:** The raid after 120 seconds should depend on the difficulty: 3 spearmen on Standard, 6 on Moderate, 10 on Hard. Write it in Python.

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
        raid.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=60 + i % 4, location_y=60 + i // 4)
```

On the other levels, Easiest, Hardest and Extreme, nobody comes at all. Add a line for each that you allow. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 340

> **They ask:** What parameters can I give `new_effect.place_foundation`?

**Vitruvius:** For the effect Place Foundation, `new_effect.place_foundation` takes: `object_list_unit_id`, `source_player`, `location_x`, `location_y`.

Fill in only those you need, always by name.

---

### 341

> **They ask:** What does the effect Display Instructions do in the scenario editor?

**Vitruvius:** `Display Instructions` shows a text in a panel, with the picture of a unit. All players see it, and a panel holds one text at a time.

In Python, with AoE2ScenarioParser:

```python
trigger.new_effect.display_instructions(object_list_unit_id=UnitInfo.ARCHER.ID, source_player=PlayerId.ONE, display_time=10,
                                       instruction_panel_position=PanelLocation.TOP, play_sound=True, message="Salve!")
```

---

### 342

> **They ask:** Day and night in my scenario: 120 seconds of light, 60 seconds of dark, forever. With Python, please.

**Vitruvius:** Two triggers wake each other in turn. Neither of them loops: each sleeps after its work until the other switches it on.

```python
from AoE2ScenarioParser.datasets.trigger_lists import ColorMood

dusk = tm.add_trigger("Dusk")
dawn = tm.add_trigger("Dawn", enabled=False)

dusk.new_condition.timer(timer=120)
dusk.new_effect.change_color_mood(color_mood=ColorMood.NIGHT, quantity=8)
dusk.new_effect.activate_trigger(trigger_id=dawn.trigger_id)

dawn.new_condition.timer(timer=60)
dawn.new_effect.change_color_mood(color_mood=ColorMood.DEFAULT, quantity=8)
dawn.new_effect.activate_trigger(trigger_id=dusk.trigger_id)
```

A timer counts from the moment when its trigger is switched on. That is what makes this simple. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 343

> **They ask:** new_effect.freeze_object: what are the exact parameter names?

**Vitruvius:** For the effect Freeze Object, `new_effect.freeze_object` takes: `object_list_unit_id`, `source_player`, `area_x1`, `area_y1`, `area_x2`, `area_y2`, `object_group`, `object_type`, `selected_object_ids`, `max_units_affected`.

Fill in only those you need, always by name. The four `area_` fields go together. Use `object_list_unit_id` for a kind of unit, and `selected_object_ids` for certain ones on the map.

---

### 344

> **They ask:** How do I give a losing player reinforcements? 5 knights when he is down to 3 soldiers, after 120 seconds at the earliest. Write it in Python.

**Vitruvius:** `Own Fewer Objects` means "at most": with 3, it is true at 3 soldiers as well as at none.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.trigger_lists import ObjectType
from AoE2ScenarioParser.datasets.units import UnitInfo

relief = tm.add_trigger("Relief")
relief.new_condition.timer(timer=120)
relief.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity=3)
for i in range(5):
    relief.new_effect.create_object(object_list_unit_id=UnitInfo.KNIGHT.ID, source_player=PlayerId.ONE, location_x=68 + i % 3, location_y=68 + i // 3)
relief.new_effect.change_view(source_player=PlayerId.ONE, location_x=68, location_y=68, scroll=True, quantity=2)
relief.new_effect.send_chat(source_player=PlayerId.ONE, message="Help has come!")
```

The timer matters. In the first second the player may not have an army yet, and the relief would be spent at once. `scenario` is the file you have opened, and `tm` is `scenario.trigger_manager`. Save under a new name.

---

### 345

> **They ask:** What parameters can I give `new_effect.change_technology_research_time`?

**Vitruvius:** For the effect Change Technology Research Time, `new_effect.change_technology_research_time` takes: `quantity`, `source_player`, `technology`.

Fill in only those you need, always by name.

---

[Next page](scenario_v1_05.md)
