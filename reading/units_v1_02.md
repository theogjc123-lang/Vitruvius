# New units: data mods, page 2 of 6

### 20

> **They ask:** How do I take the Monk out of the game with a data mod?

**Vitruvius:** Switch it off twice: for the beginning, and wherever a technology would switch it on.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
UNIT = 125                         # Monk

for civ in dat.civs:
    if civ.units[UNIT] is not None:
        civ.units[UNIT].enabled = 0
for effect in dat.effects:
    for command in effect.effect_commands:
        if command.type in (2, 12) and command.a == UNIT:
            command.b = 0                # no technology may switch it on again

dat.save('changed.dat')
```

The first loop alone is not enough. Many units begin with `enabled = 0` and come with an age or a building, by a command of type 2. Do not delete the unit from the list, for then all numbers behind it would be wrong.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 21

> **They ask:** Where in the data file is the dead body of a unit? I use genieutils-py.

**Vitruvius:** `unit.dead_unit_id`

The number of another unit that appears when this one dies.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 22

> **They ask:** The Saracens should get a second unique unit.

**Vitruvius:** Gladly. Here is the **Ansar**, the chosen riders of the guard. If you had something else in mind, say so.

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

---

### 23

> **They ask:** I gave my unit number 3000, because that was surely free.
>
> ```python
> new_id = 3000
> unit.id = new_id
> civ.units.append(unit)
> ```

**Vitruvius:** You cannot choose the number. It **is** the place in the list, and `append` puts the unit at the end. Ask how long the list is before you add:

```python
new_id = len(dat.civs[0].units)
unit.id = unit.copy_id = unit.base_id = new_id
civ.units.append(unit)
```

---

### 24

> **They ask:** The Romans should get a second unique unit.

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Praetorian**, the guard of the emperor, and sometimes his heir. Name and numbers are easy to change.

I copy the Man-at-Arms and change:
- hit points 45 → 80
- seconds to train 21 → 18
- melee attack 6 → 11
- melee armour 0 → 3
- pierce armour 1 → 2
- price 50 food, 20 gold → 70 food, 45 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 75                    # Man-at-Arms, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 45}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[883].civ        # Ballistas belongs to the Romans, so this is their number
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
    unit.name = 'Praetorian'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 80
    put(unit.type_50.attacks, 4, 11)        # melee
    unit.type_50.displayed_attack = 11
    put(unit.type_50.armours, 4, 3)         # melee
    unit.type_50.displayed_melee_armour = 3
    put(unit.type_50.armours, 3, 2)         # pierce
    unit.creatable.displayed_pierce_armour = 2
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 18
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Praetorian is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Praetorian"
6900 "Create Praetorian"
26900 "Create <b>Praetorian</b> (<cost>)<br>\nThe guard of the emperor, and sometimes his heir.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Praetorian"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Man-at-Arms. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Man-at-Arms by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 25

> **They ask:** How strong may a new unit be?

**Vitruvius:** Strong in **one** thing, and weak in another that the enemy can use. The Mameluke beats riders and falls to archers. That is why one may like him and still beat him.

I take the nearest relative, change two or three numbers, and let the price rise with them. A rule of thumb: whoever is better in everything must cost more in everything. Then play against the computer, and afterwards against someone who wants to win.

---

### 26

> **They ask:** Where in the data file is the hit points of a unit? I use genieutils-py.

**Vitruvius:** `unit.hit_points`

A whole number. The editor's note says that -1 makes a unit that dies at once.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 27

> **They ask:** I want to make a new unit for the Chinese

**Vitruvius:** A proposal: the **Heavy Repeater**, many bolts and a patient crew.

I copy the Scorpion and change:
- hit points 40 → 45
- seconds between two attacks 3.6 → 2.4
- pierce attack 11 → 8
- price 75 gold, 75 wood → 85 gold, 85 wood

It can be trained as soon as you have the building (Siege Workshop), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 279                    # Scorpion, the unit we copy
SIEGE_WORKSHOP = 49
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 85, GOLD: 85}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[462].civ        # Great Wall belongs to the Chinese, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

def put(rows, kind, amount):
    """Sets an attack or an armour; adds the line if the unit has none of this class"""
    row = next((r for r in rows if r.class_ == kind), None)
    if row is None:
        rows.append(AttackOrArmor(kind, amount))
    else:
        row.amount = amount


# 1. A button that nobody uses in this building
taken = {p.button_id for t in dat.techs if t.civ in (-1, owner) for p in t.research_locations if p.location_id == SIEGE_WORKSHOP}
taken |= {p.button_id for u in dat.civs[owner].units if u and u.creatable for p in u.creatable.train_locations if p.unit_id == SIEGE_WORKSHOP}
free = [b for b in range(1, 16) if b not in taken]
print('free buttons:', free)

# 2. The copy. Every civilization gets it, but only one may train it
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.id = unit.copy_id = unit.base_id = new_id
    unit.name = 'Heavy Repeater'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 45
    unit.type_50.reload_time = unit.type_50.displayed_reload_time = 2.4
    put(unit.type_50.attacks, 3, 8)         # pierce
    unit.type_50.displayed_attack = 8
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = SIEGE_WORKSHOP, free[0], 30
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Heavy Repeater is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Heavy Repeater"
6900 "Create Heavy Repeater"
26900 "Create <b>Heavy Repeater</b> (<cost>)<br>\nMany bolts and a patient crew.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Heavy Repeater"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Scorpion. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Scorpion by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 28

> **They ask:** I want to make a new unit for the Turks

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Solak**, the bodyguard, who walks beside the sultan. Name and numbers are easy to change.

I copy the Janissary and change:
- hit points 35 → 45
- range 7 → 6
- melee armour 1 → 2
- pierce armour 0 → 2
- price 60 food, 55 gold → 65 food, 60 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 46                    # Janissary, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 65, GOLD: 60}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[491].civ        # Sipahi belongs to the Turks, so this is their number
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
    unit.name = 'Solak'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 45
    unit.type_50.max_range = unit.type_50.displayed_range = 6.0
    put(unit.type_50.armours, 4, 2)         # melee
    unit.type_50.displayed_melee_armour = 2
    put(unit.type_50.armours, 3, 2)         # pierce
    unit.creatable.displayed_pierce_armour = 2
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 21
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Solak is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Solak"
6900 "Create Solak"
26900 "Create <b>Solak</b> (<cost>)<br>\nThe bodyguard, who walks beside the sultan.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Solak"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Janissary. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Janissary by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 29

> **They ask:** Can you design a new unit for the Persians? Surprise me.

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Shield Rider**, a wall that gallops. Name and numbers are easy to change.

I copy the Cataphract and change:
- hit points 110 → 125
- speed 1.35 → 1.25
- attack against infantry 13 → 15
- melee armour 2 → 3
- price 70 food, 75 gold → 75 food, 85 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 40                    # Cataphract, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 75, GOLD: 85}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[488].civ        # Kamandaran belongs to the Persians, so this is their number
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
    unit.name = 'Shield Rider'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 125
    unit.speed = 1.25
    put(unit.type_50.attacks, 1, 15)        # infantry
    put(unit.type_50.armours, 4, 3)         # melee
    unit.type_50.displayed_melee_armour = 3
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 20
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Shield Rider is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Shield Rider"
6900 "Create Shield Rider"
26900 "Create <b>Shield Rider</b> (<cost>)<br>\nA wall that gallops.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Shield Rider"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Cataphract. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Cataphract by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 30

> **They ask:** I want a new unit for the Britons: a crossbowman with longer range but fewer HP.

**Vitruvius:** The **Forester**, he knows every tree, and every deer. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

I copy the Crossbowman and change:
- hit points 35 → 32
- range 5 → 6
- line of sight 7 → 8
- seconds to train 27 → 24
- price 45 gold, 25 wood → 50 gold, 35 wood

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 24                    # Crossbowman, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 35, GOLD: 50}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[3].civ          # Yeomen belongs to the Britons, so this is their number
new_id = len(dat.civs[0].units)        # the next free place is the number of the new unit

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
    unit.name = 'Forester'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 32
    unit.line_of_sight = 8.0
    unit.type_50.max_range = unit.type_50.displayed_range = 6.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 24
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Forester is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Forester"
6900 "Create Forester"
26900 "Create <b>Forester</b> (<cost>)<br>\nHe knows every tree, and every deer.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Forester"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Crossbowman. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Crossbowman by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 31

> **They ask:** I want the Hand Cannoneer to be able to mount and become a Conquistador, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 5, 771              # Hand Cannoneer, Conquistador

for civ in dat.civs:
    for unit_id, becomes in ((FOOT, HORSE), (HORSE, FOOT)):
        unit = civ.units[unit_id]
        if unit is not None:
            unit.trait |= 8              # may change its form
            unit.nothing = becomes       # into this one

dat.save('changed.dat')
```

`trait` holds eight small switches in one number, and 8 is the one for changing. `|=` turns it on without touching the others. `nothing` is an unlucky name for the number of the other form.

Think of the price: whoever trains the cheaper one gets the dearer one for nothing. The published mod "Pocket Horse Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 32

> **They ask:** make me a new unique unit for Koreans

**Vitruvius:** Gladly. Here is the **River Lancer**, who shoots across the water. If you had something else in mind, say so.

I copy the Cavalry Archer and change:
- hit points 50 → 45
- range 4 → 5
- price 60 gold, 40 wood → 70 gold, 45 wood

It can be trained as soon as you have the building (Archery Range), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 39                    # Cavalry Archer, the unit we copy
ARCHERY_RANGE = 87
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 45, GOLD: 70}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[486].civ        # Eupseong belongs to the Koreans, so this is their number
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
    unit.name = 'River Lancer'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 45
    unit.type_50.max_range = unit.type_50.displayed_range = 5.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = ARCHERY_RANGE, free[0], 37
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('River Lancer is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "River Lancer"
6900 "Create River Lancer"
26900 "Create <b>River Lancer</b> (<cost>)<br>\nWho shoots across the water.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create River Lancer"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Cavalry Archer. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Cavalry Archer by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 33

> **They ask:** New unit for the Slavs please, called "Hearth Companion": a Boyar with more pierce armour.

**Vitruvius:** The **Hearth Companion**, he eats at the table of the prince. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

---

### 34

> **They ask:** I want the Spearman to be able to mount and become a Camel Rider, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 93, 329              # Spearman, Camel Rider

for civ in dat.civs:
    for unit_id, becomes in ((FOOT, HORSE), (HORSE, FOOT)):
        unit = civ.units[unit_id]
        if unit is not None:
            unit.trait |= 8              # may change its form
            unit.nothing = becomes       # into this one

dat.save('changed.dat')
```

`trait` holds eight small switches in one number, and 8 is the one for changing. `|=` turns it on without touching the others. `nothing` is an unlucky name for the number of the other form.

Think of the price: whoever trains the cheaper one gets the dearer one for nothing. The published mod "Pocket Horse Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 35

> **They ask:** make me a new unique unit for Mayans

**Vitruvius:** A proposal: the **Holkan**, the brave ones of the town.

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

---

### 36

> **They ask:** I want a new unit for the Teutons, "Halfbrother": a cheap knight with fewer HP.

**Vitruvius:** The **Halfbrother**, who fights for the Order without the white cloak.

I copy the Knight and change:
- hit points 100 → 85
- seconds to train 30 → 22
- melee attack 10 → 9
- price 60 food, 75 gold → 55 food, 55 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 38                    # Knight, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 55, GOLD: 55}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[489].civ        # Ironclad belongs to the Teutons, so this is their number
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
    unit.name = 'Halfbrother'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 85
    put(unit.type_50.attacks, 4, 9)         # melee
    unit.type_50.displayed_attack = 9
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Halfbrother is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Halfbrother"
6900 "Create Halfbrother"
26900 "Create <b>Halfbrother</b> (<cost>)<br>\nWho fights for the Order without the white cloak.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Halfbrother"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Knight. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Knight by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** I do not want it to look like the Knight. Could it look like a Cataphract?

**Vitruvius:** Yes, it can borrow the pictures of another unit. I take the Cataphract, number 40. Put this inside the loop, directly above `place = ...`:

```python
    LOOK = 40                    # Cataphract
    other = civ.units[LOOK]
    unit.icon_id = other.icon_id
    unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
    unit.damage_graphics = copy.deepcopy(other.damage_graphics)
    unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
    unit.type_50.attack_graphic = other.type_50.attack_graphic
    unit.dead_unit_id = other.dead_unit_id        # the body that remains
```

Choose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the Knight.

---

### 37

> **They ask:** genieutils: which field holds the area of damage of a unit?

**Vitruvius:** `unit.type_50.blast_width`

The radius in tiles. `blast_attack_level` beside it says whom it hits: 3 only the target, 2 also units near it, 1 trees as well, 0 everything.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 38

> **They ask:** data mod, Koreans, a cavalry archer with longer range, trained at the Archery Range

**Vitruvius:** The **River Lancer**, who shoots across the water. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

I copy the Cavalry Archer and change:
- hit points 50 → 45
- range 4 → 5
- price 60 gold, 40 wood → 70 gold, 45 wood

It can be trained as soon as you have the building (Archery Range), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 39                    # Cavalry Archer, the unit we copy
ARCHERY_RANGE = 87
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 45, GOLD: 70}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[486].civ        # Eupseong belongs to the Koreans, so this is their number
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
    unit.name = 'River Lancer'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 45
    unit.type_50.max_range = unit.type_50.displayed_range = 5.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = ARCHERY_RANGE, free[0], 37
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('River Lancer is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "River Lancer"
6900 "Create River Lancer"
26900 "Create <b>River Lancer</b> (<cost>)<br>\nWho shoots across the water.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create River Lancer"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Cavalry Archer. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Cavalry Archer by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 39

> **They ask:** I want to make a new unit for the Mongols

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Night Guard**, whoever passes the tent after dusk is arrested. Name and numbers are easy to change.

I copy the Mangudai and change:
- hit points 60 → 80
- speed 1.4 → 1.35
- pierce armour 0 → 1
- price 65 gold, 55 wood → 75 gold, 60 wood

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 11                    # Mangudai, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {WOOD: 60, GOLD: 75}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[487].civ        # Nomads belongs to the Mongols, so this is their number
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
    unit.name = 'Night Guard'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 80
    unit.speed = 1.35
    put(unit.type_50.armours, 3, 1)         # pierce
    unit.creatable.displayed_pierce_armour = 1
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 26
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Night Guard is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Night Guard"
6900 "Create Night Guard"
26900 "Create <b>Night Guard</b> (<cost>)<br>\nWhoever passes the tent after dusk is arrested.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Night Guard"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Mangudai. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Mangudai by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 40

> **They ask:** How do I take the Scorpion out of the game with a data mod?

**Vitruvius:** Switch it off twice: for the beginning, and wherever a technology would switch it on.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
UNIT = 279                         # Scorpion

for civ in dat.civs:
    if civ.units[UNIT] is not None:
        civ.units[UNIT].enabled = 0
for effect in dat.effects:
    for command in effect.effect_commands:
        if command.type in (2, 12) and command.a == UNIT:
            command.b = 0                # no technology may switch it on again

dat.save('changed.dat')
```

The first loop alone is not enough. Many units begin with `enabled = 0` and come with an age or a building, by a command of type 2. Do not delete the unit from the list, for then all numbers behind it would be wrong.

Upgrades of the Scorpion are units of their own. If the game gives them in another way, they must be treated likewise. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 41

> **They ask:** When a Battering Ram dies, a Militia should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 1258, 74              # Battering Ram, Militia

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the Battering Ram himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 42

> **They ask:** Can I make a new unit without a data mod?

**Vitruvius:** A wholly new one, no: its number has to be in the data file. But you can give an existing unit, which nobody meets in an ordinary game, a second life. Choose a hero, for example.

In a scenario, triggers can change its name, its numbers, its price and the building that trains it. In a random map, `effect_amount` can do much of the same: `ENABLE_OBJECT` makes a unit available, and `SET_ATTRIBUTE` with `ATTR_TRAIN_LOCATION` and `ATTR_TRAIN_BUTTON` gives it a building and a button. XS has the same under names such as `cTrainLocation`.

For most wishes this is enough, and your friends need not install anything. Mind that a hero may heal himself or refuse conversion. I have not tried it in the game.

---

### 43

> **They ask:** The Japanese should get a second unique unit.

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Ronin**, a man without a lord, and without mercy. Name and numbers are easy to change.

I copy the Samurai and change:
- speed 1 → 1.1
- melee attack 10 → 13
- melee armour 1 → 0
- pierce armour 1 → 0
- price 45 food, 30 gold → 50 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 291                    # Samurai, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 50, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[484].civ        # Yasama belongs to the Japanese, so this is their number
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
    unit.name = 'Ronin'
    unit.enabled = 1 if number == owner else 0
    unit.speed = 1.1
    put(unit.type_50.attacks, 4, 13)        # melee
    unit.type_50.displayed_attack = 13
    put(unit.type_50.armours, 4, 0)         # melee
    unit.type_50.displayed_melee_armour = 0
    put(unit.type_50.armours, 3, 0)         # pierce
    unit.creatable.displayed_pierce_armour = 0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 9
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Ronin is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Ronin"
6900 "Create Ronin"
26900 "Create <b>Ronin</b> (<cost>)<br>\nA man without a lord, and without mercy.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Ronin"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Samurai. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Samurai by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

[Next page](units_v1_03.md)
