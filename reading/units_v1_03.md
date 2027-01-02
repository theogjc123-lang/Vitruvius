# New units: data mods, page 3 of 6

### 44

> **They ask:** I want a new unit for the Portuguese, "Harbour Gunner": a hand cannoneer who reloads faster.

**Vitruvius:** The **Harbour Gunner**, more powder than patience.

I copy the Hand Cannoneer and change:
- seconds between two attacks 3.45 → 2.8
- pierce attack 17 → 15
- price 45 food, 50 gold → 50 food, 60 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 5                    # Hand Cannoneer, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 50, GOLD: 60}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[572].civ        # Carrack belongs to the Portuguese, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Harbour Gunner'
    unit.enabled = 1 if number == owner else 0
    unit.type_50.reload_time = unit.type_50.displayed_reload_time = 2.8
    put(unit.type_50.attacks, 3, 15)        # pierce
    unit.type_50.displayed_attack = 15
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 34
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Harbour Gunner is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Harbour Gunner"
6900 "Create Harbour Gunner"
26900 "Create <b>Harbour Gunner</b> (<cost>)<br>\nMore powder than patience.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Harbour Gunner"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Hand Cannoneer. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Hand Cannoneer by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Does it get the upgrades of the Hand Cannoneer?

**Vitruvius:** Only those meant for a whole class of units. Where an effect names unit 5, it means exactly that one. This block gives every such command a twin for the Harbour Gunner. Put it directly above `dat.save`:

```python
# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)
```

`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the Hand Cannoneer would also swallow your Harbour Gunner.

---

### 45

> **They ask:** After the game update my new unit has another number. Why?

**Vitruvius:** The makers have added units of their own, so the list was longer when your script ran, and yours stands further back. That is right and necessary.

But everything of yours that names the old number must follow: maps with a `#const`, AIs, scenarios, other scripts. So let the script print the number at the end, and read it after each update.

---

### 46

> **They ask:** Where in the data file is the place in the scenario editor of a unit? I use genieutils-py.

**Vitruvius:** `unit.hide_in_editor`

0 shows it, 1 hides it. In DE 2 shows it in the list of the others.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 47

> **They ask:** I want a new unit for the Slavs, "Hearth Companion": a Boyar with more pierce armour.

**Vitruvius:** The **Hearth Companion**, he eats at the table of the prince.

I copy the Boyar and change:
- hit points 100 → 110
- pierce armour 2 → 4
- price 60 food, 70 gold → 65 food, 85 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 876                    # Boyar, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 65, GOLD: 85}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[455].civ        # Detinets belongs to the Slavs, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Hearth Companion'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 110
    put(unit.type_50.armours, 3, 4)         # pierce
    unit.creatable.displayed_pierce_armour = 4
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 15
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Hearth Companion is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Hearth Companion"
6900 "Create Hearth Companion"
26900 "Create <b>Hearth Companion</b> (<cost>)<br>\nHe eats at the table of the prince.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Hearth Companion"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Boyar. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Boyar by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it look different from the Boyar?

**Vitruvius:** Yes, it can borrow the pictures of another unit. I take the Knight, number 38. Put this inside the loop, directly above `place = ...`:

```python
    LOOK = 38                    # Knight
    other = civ.units[LOOK]
    unit.icon_id = other.icon_id
    unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
    unit.damage_graphics = copy.deepcopy(other.damage_graphics)
    unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
    unit.type_50.attack_graphic = other.type_50.attack_graphic
    unit.dead_unit_id = other.dead_unit_id        # the body that remains
```

Choose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the Boyar.

---

### 48

> **They ask:** I want a new unit for the Celts, "Gallowglass": a slow, strong foot soldier.

**Vitruvius:** The **Gallowglass**, a hired axe from the western isles.

I copy the Man-at-Arms and change:
- hit points 45 → 85
- speed 0.96 → 0.9
- seconds to train 21 → 16
- melee attack 6 → 13
- melee armour 0 → 2
- price 50 food, 20 gold → 65 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 75                    # Man-at-Arms, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 65, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[482].civ        # Stronghold belongs to the Celts, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Gallowglass'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 85
    unit.speed = 0.9
    put(unit.type_50.attacks, 4, 13)        # melee
    unit.type_50.displayed_attack = 13
    put(unit.type_50.armours, 4, 2)         # melee
    unit.type_50.displayed_melee_armour = 2
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 16
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Gallowglass is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Gallowglass"
6900 "Create Gallowglass"
26900 "Create <b>Gallowglass</b> (<cost>)<br>\nA hired axe from the western isles.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Gallowglass"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Man-at-Arms. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Man-at-Arms by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** On second thought, let every civilization have it.

**Vitruvius:** In the loop, one line:

```python
    unit.enabled = 1
```

And the button must now be free for **all**, so the search looks at every civilization:

```python
taken = {p.button_id for t in dat.techs for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for c in dat.civs for u in c.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
```

If `free` is empty after that, this building is full for somebody. Then choose another one.

---

### 49

> **They ask:** Can I use my own 3D model for a new unit?

**Vitruvius:** Not directly. The game draws units from finished pictures, one for every direction and every step, and not from a model. You would have to render your model from all sides, turn the pictures into the format of the game, and give them to the unit in the data file. That is a long work, and another craft than mine.

Begin with the pictures of an existing unit. If the unit is fun to play, the picture can follow.

---

### 50

> **They ask:** I want a new unit for the Malians, "Gold Coast Archer": an archer with more range.

**Vitruvius:** The **Gold Coast Archer**, whose bow is worth less than his bracelet.

I copy the Archer and change:
- range 4 → 5
- line of sight 6 → 7
- price 45 gold, 25 wood → 55 gold, 30 wood

It can be trained as soon as you have the building (Archery Range), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 4                    # Archer, the unit we copy
ARCHERY_RANGE = 87
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 30, GOLD: 55}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[576].civ        # Tigui belongs to the Malians, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == ARCHERY_RANGE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == ARCHERY_RANGE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Gold Coast Archer'
    unit.enabled = 1 if number == owner else 0
    unit.line_of_sight = 7.0
    unit.type_50.max_range = unit.type_50.displayed_range = 5.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = ARCHERY_RANGE, free[0], 35
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Gold Coast Archer is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Gold Coast Archer"
6900 "Create Gold Coast Archer"
26900 "Create <b>Gold Coast Archer</b> (<cost>)<br>\nWhose bow is worth less than his bracelet.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Gold Coast Archer"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Archer. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Archer by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** It should only come in the Imperial Age.

**Vitruvius:** Then nobody has it at first, and a technology unlocks it. Three changes.

At the top, under the first `from genieutils`:

```python
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost
```

In the loop, instead of the line with `unit.enabled`:

```python
    unit.enabled = 0
```

And directly above `dat.save`:

```python
# 3. Only from the Imperial Age, for a fee
dat.effects.append(Effect('Gold Coast Archer', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[576])
tech.name, tech.effect_id = 'Gold Coast Archer', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(ARCHERY_RANGE, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

I have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.

---

### 51

> **They ask:** I want a new unit for the Khmer, "Royal Scout": a scout with more HP.

**Vitruvius:** The **Royal Scout**, who counts the elephants of the others.

I copy the Scout Cavalry and change:
- hit points 45 → 65
- line of sight 4 → 7
- price 80 food → 90 food

It can be trained as soon as you have the building (Stable), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 448                    # Scout Cavalry, the unit we copy
STABLE = 101
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 90}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[622].civ        # Tusk Swords belongs to the Khmer, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == STABLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == STABLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Royal Scout'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 65
    unit.line_of_sight = 7.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 30
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Royal Scout is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Royal Scout"
6900 "Create Royal Scout"
26900 "Create <b>Royal Scout</b> (<cost>)<br>\nWho counts the elephants of the others.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Royal Scout"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Scout Cavalry. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Scout Cavalry by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** On second thought, let every civilization have it.

**Vitruvius:** In the loop, one line:

```python
    unit.enabled = 1
```

And the button must now be free for **all**, so the search looks at every civilization:

```python
taken = {p.button_id for t in dat.techs for p in t.research_locations if p.location_id == STABLE}
taken |= {p.button_id for c in dat.civs for u in c.units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == STABLE}
```

If `free` is empty after that, this building is full for somebody. Then choose another one.

---

### 52

> **They ask:** I want to make a new unit for the Portuguese

**Vitruvius:** Gladly. Here is the **Harbour Gunner**, more powder than patience. If you had something else in mind, say so.

I copy the Hand Cannoneer and change:
- seconds between two attacks 3.45 → 2.8
- pierce attack 17 → 15
- price 45 food, 50 gold → 50 food, 60 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 5                    # Hand Cannoneer, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 50, GOLD: 60}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[572].civ        # Carrack belongs to the Portuguese, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Harbour Gunner'
    unit.enabled = 1 if number == owner else 0
    unit.type_50.reload_time = unit.type_50.displayed_reload_time = 2.8
    put(unit.type_50.attacks, 3, 15)        # pierce
    unit.type_50.displayed_attack = 15
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 34
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Harbour Gunner is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Harbour Gunner"
6900 "Create Harbour Gunner"
26900 "Create <b>Harbour Gunner</b> (<cost>)<br>\nMore powder than patience.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Harbour Gunner"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Hand Cannoneer. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Hand Cannoneer by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 53

> **They ask:** unit smallest range in the dat with Python?

**Vitruvius:** `unit.type_50.min_range`

In tiles. Whoever stands nearer cannot be hit; that is why siege engines fear riders.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 54

> **They ask:** Where in the data file is the range of a unit? I use genieutils-py.

**Vitruvius:** `unit.type_50.max_range`

In tiles. Set `unit.type_50.displayed_range` to the same number, for that is the one the player reads.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 55

> **They ask:** The Franks can train my Saracen unit as well.
>
> ```python
> for civ in dat.civs:
>     ...
>     unit.enabled = 1
> ```

**Vitruvius:** You switch it on for everybody. All must **have** the copy, or the numbers no longer agree, but only one may train it:

```python
owner = dat.techs[28].civ            # the Saracens
for number, civ in enumerate(dat.civs):
    ...
    unit.enabled = 1 if number == owner else 0
```

---

### 56

> **They ask:** I want a new unit for the Saracens, "Ansar": a tougher Mameluke, better still against cavalry.

**Vitruvius:** The **Ansar**, the chosen riders of the guard.

I copy the Mameluke and change:
- hit points 80 → 95
- seconds to train 23 → 26
- attack against cavalry 9 → 12
- price 55 food, 85 gold → 70 food, 95 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 282                    # Mameluke, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 95}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[28].civ         # Bimaristan belongs to the Saracens, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Ansar'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 95
    put(unit.type_50.attacks, 8, 12)        # cavalry
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 26
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Ansar is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Ansar"
6900 "Create Ansar"
26900 "Create <b>Ansar</b> (<cost>)<br>\nThe chosen riders of the guard.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Ansar"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Mameluke. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Mameluke by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Splendid. And an elite version in the Imperial Age?

**Vitruvius:** Gladly: 110 hit points and 10 attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:

```python
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost
```

and this directly above `dat.save`:

```python
# 3. The elite version, and the technology that leads to it
elite_id = new_id + 1
for civ in dat.civs:
    elite = copy.deepcopy(civ.units[new_id])
    civ.units.append(elite)
    if elite is None:
        continue
    elite.id = elite.copy_id = elite.base_id = elite_id
    elite.name, elite.enabled = 'Elite Ansar', 0
    elite.hit_points = 110
    for attack in elite.type_50.attacks:
        if attack.class_ == 4:
            attack.amount = elite.type_50.displayed_attack = 10

dat.effects.append(Effect('Elite Ansar', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[28])
tech.name, tech.effect_id = 'Elite Ansar', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(CASTLE, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

The name of the technology is a text of its own, for example `7900 "Elite Ansar"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite Ansar".

---

### 57

> **They ask:** When a War Elephant dies, a Militia should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 239, 74              # War Elephant, Militia

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the War Elephant himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 58

> **They ask:** genieutils: which field holds the missiles in one shot of a unit?

**Vitruvius:** `unit.creatable.total_projectiles`

With `max_total_projectiles` as the limit when men are garrisoned inside.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 59

> **They ask:** I press the button of my new unit and out comes a plain Mameluke. Or is it the other way round? One of the two buttons is missing.
>
> ```python
> place.unit_id, place.button_id = CASTLE, 1
> ```

**Vitruvius:** Button 1 of the Castle already belongs to the unique unit, and two things on one button hide each other. Look for a free one first:

```python
taken = {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
taken |= {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
place.unit_id, place.button_id = CASTLE, free[0]
```

---

### 60

> **They ask:** I want a new unit for the Spanish, "Rodelero": a swordsman who stands arrows well.

**Vitruvius:** The **Rodelero**, sword and small round shield.

I copy the Man-at-Arms and change:
- hit points 45 → 60
- seconds to train 21 → 14
- melee attack 6 → 9
- pierce armour 1 → 5
- price 50 food, 20 gold → 60 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 75                    # Man-at-Arms, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 60, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[492].civ        # Inquisition belongs to the Spanish, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Rodelero'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 60
    put(unit.type_50.attacks, 4, 9)         # melee
    unit.type_50.displayed_attack = 9
    put(unit.type_50.armours, 3, 5)         # pierce
    unit.creatable.displayed_pierce_armour = 5
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 14
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Rodelero is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Rodelero"
6900 "Create Rodelero"
26900 "Create <b>Rodelero</b> (<cost>)<br>\nSword and small round shield.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Rodelero"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Man-at-Arms. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Man-at-Arms by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Splendid. And an elite version in the Imperial Age?

**Vitruvius:** Gladly: 75 hit points and 11 attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:

```python
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost
```

and this directly above `dat.save`:

```python
# 3. The elite version, and the technology that leads to it
elite_id = new_id + 1
for civ in dat.civs:
    elite = copy.deepcopy(civ.units[new_id])
    civ.units.append(elite)
    if elite is None:
        continue
    elite.id = elite.copy_id = elite.base_id = elite_id
    elite.name, elite.enabled = 'Elite Rodelero', 0
    elite.hit_points = 75
    for attack in elite.type_50.attacks:
        if attack.class_ == 4:
            attack.amount = elite.type_50.displayed_attack = 11

dat.effects.append(Effect('Elite Rodelero', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[492])
tech.name, tech.effect_id = 'Elite Rodelero', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(CASTLE, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

The name of the technology is a text of its own, for example `7900 "Elite Rodelero"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite Rodelero".

---

### 61

> **They ask:** The attack of my unit is 14 in the fight but the game shows 8.

**Vitruvius:** The fight and the screen read two different fields. You have changed only the first:

```python
for attack in unit.type_50.attacks:
    if attack.class_ == 4:
        attack.amount = 14                  # this strikes
unit.type_50.displayed_attack = 14          # this is shown
```

The same is true of range, armour and the time between two attacks.

---

### 62

> **They ask:** When a Knight dies, a Man-at-Arms should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 38, 75              # Knight, Man-at-Arms

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the Knight himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 63

> **They ask:** I want a new unit for the Mayans, "Holkan": a fast spearman.

**Vitruvius:** The **Holkan**, the brave ones of the town.

I copy the Spearman and change:
- speed 1 → 1.15
- melee attack 3 → 4
- price 35 food, 25 wood → 40 food, 25 wood

It can be trained as soon as you have the building (Barracks), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 93                    # Spearman, the unit we copy
BARRACKS = 12
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 40, WOOD: 25}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[485].civ        # Hul'che Javelineers belongs to the Mayans, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == BARRACKS}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == BARRACKS}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Holkan'
    unit.enabled = 1 if number == owner else 0
    unit.speed = 1.15
    put(unit.type_50.attacks, 4, 4)         # melee
    unit.type_50.displayed_attack = 4
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = BARRACKS, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Holkan is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Holkan"
6900 "Create Holkan"
26900 "Create <b>Holkan</b> (<cost>)<br>\nThe brave ones of the town.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Holkan"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Spearman. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Spearman by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Splendid. And an elite version in the Imperial Age?

**Vitruvius:** Gladly: 60 hit points and 6 attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:

```python
from genieutils.effect import Effect, EffectCommand
from genieutils.tech import ResearchLocation, ResearchResourceCost
```

and this directly above `dat.save`:

```python
# 3. The elite version, and the technology that leads to it
elite_id = new_id + 1
for civ in dat.civs:
    elite = copy.deepcopy(civ.units[new_id])
    civ.units.append(elite)
    if elite is None:
        continue
    elite.id = elite.copy_id = elite.base_id = elite_id
    elite.name, elite.enabled = 'Elite Holkan', 0
    elite.hit_points = 60
    for attack in elite.type_50.attacks:
        if attack.class_ == 4:
            attack.amount = elite.type_50.displayed_attack = 6

dat.effects.append(Effect('Elite Holkan', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[485])
tech.name, tech.effect_id = 'Elite Holkan', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(BARRACKS, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

The name of the technology is a text of its own, for example `7900 "Elite Holkan"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite Holkan".

---

### 64

> **They ask:** How do I make a unit "Bridge Guard" that only the Italians can train? It should be a crossbowman with armour.

**Vitruvius:** The **Bridge Guard**, paid by the day, and the day is long. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

I copy the Crossbowman and change:
- hit points 35 → 45
- speed 0.96 → 0.9
- seconds to train 27 → 22
- melee armour 0 → 1
- pierce armour 0 → 2
- price 45 gold, 25 wood → 55 gold, 30 wood

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 24                    # Crossbowman, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 30, GOLD: 55}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[499].civ        # Silk Road belongs to the Italians, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Bridge Guard'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 45
    unit.speed = 0.9
    put(unit.type_50.armours, 4, 1)         # melee
    unit.type_50.displayed_melee_armour = 1
    put(unit.type_50.armours, 3, 2)         # pierce
    unit.creatable.displayed_pierce_armour = 2
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Bridge Guard is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Bridge Guard"
6900 "Create Bridge Guard"
26900 "Create <b>Bridge Guard</b> (<cost>)<br>\nPaid by the day, and the day is long.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Bridge Guard"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Crossbowman. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Crossbowman by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 65

> **They ask:** I want a new unit for the Magyars, "Black Rider": a Magyar Huszar with more armour.

**Vitruvius:** The **Black Rider**, paid on time, and therefore loyal.

I copy the Magyar Huszar and change:
- hit points 80 → 90
- speed 1.5 → 1.4
- melee armour 0 → 2
- pierce armour 2 → 3
- price 35 food, 45 gold → 45 food, 60 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 869                    # Magyar Huszar, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 45, GOLD: 60}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[514].civ        # Corvinian Army belongs to the Magyars, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == CASTLE}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == CASTLE}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Black Rider'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 90
    unit.speed = 1.4
    put(unit.type_50.armours, 4, 2)         # melee
    unit.type_50.displayed_melee_armour = 2
    put(unit.type_50.armours, 3, 3)         # pierce
    unit.creatable.displayed_pierce_armour = 3
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 18
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Black Rider is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Black Rider"
6900 "Create Black Rider"
26900 "Create <b>Black Rider</b> (<cost>)<br>\nPaid on time, and therefore loyal.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Black Rider"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Magyar Huszar. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Magyar Huszar by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Does it get the upgrades of the Magyar Huszar?

**Vitruvius:** Only those meant for a whole class of units. Where an effect names unit 869, it means exactly that one. This block gives every such command a twin for the Black Rider. Put it directly above `dat.save`:

```python
# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)
```

`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the Magyar Huszar would also swallow your Black Rider.

---

[Next page](units_v1_04.md)
