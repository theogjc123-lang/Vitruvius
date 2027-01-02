# New units: data mods, page 1 of 6

### 1

> **They ask:** I want to make a new unit for the Britons

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Forester**, he knows every tree, and every deer. Name and numbers are easy to change.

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

### 2

> **They ask:** I want a new unit for the Romans, "Praetorian": an elite swordsman from the Castle.

**Vitruvius:** The **Praetorian**, the guard of the emperor, and sometimes his heir.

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

> **They ask:** Does it get the upgrades of the Man-at-Arms?

**Vitruvius:** Only those meant for a whole class of units. Where an effect names unit 75, it means exactly that one. This block gives every such command a twin for the Praetorian. Put it directly above `dat.save`:

```python
# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)
```

`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the Man-at-Arms would also swallow your Praetorian.

---

### 3

> **They ask:** Can you design a new unit for the Byzantines? Surprise me.

**Vitruvius:** Gladly. Here is the **Axe Guard**, northmen in the pay of the emperor. If you had something else in mind, say so.

I copy the Berserk and change:
- hit points 54 → 65
- seconds to train 14 → 18
- melee armour 1 → 2
- pierce armour 1 → 2
- price 65 food, 20 gold → 70 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 692                    # Berserk, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[464].civ        # Greek Fire belongs to the Byzantines, so this is their number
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
    unit.name = 'Axe Guard'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 65
    put(unit.type_50.armours, 4, 2)         # melee
    unit.type_50.displayed_melee_armour = 2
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
print('Axe Guard is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Axe Guard"
6900 "Create Axe Guard"
26900 "Create <b>Axe Guard</b> (<cost>)<br>\nNorthmen in the pay of the emperor.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Axe Guard"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Berserk. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Berserk by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 4

> **They ask:** I want a new unit for the Teutons: a cheap knight with fewer HP.

**Vitruvius:** The **Halfbrother**, who fights for the Order without the white cloak. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

---

### 5

> **They ask:** I want a new unit for the Saracens, "Camel Courier": a very fast camel that sees far but fights badly.

**Vitruvius:** The **Camel Courier**, who brings the news before the enemy does.

I copy the Camel Rider and change:
- hit points 100 → 70
- speed 1.45 → 1.65
- line of sight 5 → 9
- melee attack 6 → 4
- price 55 food, 60 gold → 45 food, 40 gold

It can be trained as soon as you have the building (Stable), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 329                    # Camel Rider, the unit we copy
STABLE = 101
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 45, GOLD: 40}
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
    unit.name = 'Camel Courier'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 70
    unit.speed = 1.65
    unit.line_of_sight = 9.0
    put(unit.type_50.attacks, 4, 4)         # melee
    unit.type_50.displayed_attack = 4
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Camel Courier is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Camel Courier"
6900 "Create Camel Courier"
26900 "Create <b>Camel Courier</b> (<cost>)<br>\nWho brings the news before the enemy does.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Camel Courier"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Camel Rider. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Camel Rider by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it look different from the Camel Rider?

**Vitruvius:** Yes, it can borrow the pictures of another unit. I take the Mameluke, number 282. Put this inside the loop, directly above `place = ...`:

```python
    LOOK = 282                    # Mameluke
    other = civ.units[LOOK]
    unit.icon_id = other.icon_id
    unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
    unit.damage_graphics = copy.deepcopy(other.damage_graphics)
    unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
    unit.type_50.attack_graphic = other.type_50.attack_graphic
    unit.dead_unit_id = other.dead_unit_id        # the body that remains
```

Choose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the Camel Rider.

---

### 6

> **They ask:** I want to make a new unit for the Malians

**Vitruvius:** Gladly. Here is the **Gold Coast Archer**, whose bow is worth less than his bracelet. If you had something else in mind, say so.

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

---

### 7

> **They ask:** How do I add a new unit for the Slavs?

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Hearth Companion**, he eats at the table of the prince. Name and numbers are easy to change.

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

### 8

> **They ask:** Where in the data file is the training building of a unit? I use genieutils-py.

**Vitruvius:** `unit.creatable.train_locations[0].unit_id`

The number of the building, 82 for the Castle. `button_id` beside it is the place of the button, 1 to 15 on the first page.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 9

> **They ask:** How do I add a new unit for the Spanish?

**Vitruvius:** A proposal: the **Rodelero**, sword and small round shield.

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

---

### 10

> **They ask:** Where in the data file is the line of sight of a unit? I use genieutils-py.

**Vitruvius:** `unit.line_of_sight`

In tiles. The editor's note gives 20 as the highest that has an effect.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 11

> **They ask:** How do I take the Knight out of the game with a data mod?

**Vitruvius:** Switch it off twice: for the beginning, and wherever a technology would switch it on.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
UNIT = 38                         # Knight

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

Upgrades of the Knight are units of their own. If the game gives them in another way, they must be treated likewise. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 12

> **They ask:** My unit has +12 against cavalry twice, once from the old one and once from mine.
>
> ```python
> unit.type_50.attacks.append(AttackOrArmor(8, 12))
> ```

**Vitruvius:** The Mameluke already has an attack of class 8, and your copy has inherited it. Change the line that is there:

```python
for attack in unit.type_50.attacks:
    if attack.class_ == 8:
        attack.amount = 12
```

---

### 13

> **They ask:** New unit for the Chinese please, called "Heavy Repeater": a faster shooting but weaker scorpion.

**Vitruvius:** The **Heavy Repeater**, many bolts and a patient crew. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 14

> **They ask:** genieutils: which field holds the training time of a unit?

**Vitruvius:** `unit.creatable.train_locations[0].train_time`

It belongs to the building, because one unit may be trained in several places, each with its own time and button.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 15

> **They ask:** I want a new unit for the Byzantines, "Axe Guard": their own Berserk.

**Vitruvius:** The **Axe Guard**, northmen in the pay of the emperor.

I copy the Berserk and change:
- hit points 54 → 65
- seconds to train 14 → 18
- melee armour 1 → 2
- pierce armour 1 → 2
- price 65 food, 20 gold → 70 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 692                    # Berserk, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[464].civ        # Greek Fire belongs to the Byzantines, so this is their number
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
    unit.name = 'Axe Guard'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 65
    put(unit.type_50.armours, 4, 2)         # melee
    unit.type_50.displayed_melee_armour = 2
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
print('Axe Guard is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Axe Guard"
6900 "Create Axe Guard"
26900 "Create <b>Axe Guard</b> (<cost>)<br>\nNorthmen in the pay of the emperor.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Axe Guard"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Berserk. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Berserk by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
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

### 16

> **They ask:** make me a new unique unit for Goths

**Vitruvius:** Gladly. Here is the **Oathsworn**, he will not leave the field before his lord. If you had something else in mind, say so.

I copy the Huskarl and change:
- hit points 60 → 75
- seconds to train 13 → 20
- melee attack 10 → 12
- price 75 food, 35 gold → 80 food, 45 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 41                    # Huskarl, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 80, GOLD: 45}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[16].civ         # Anarchy belongs to the Goths, so this is their number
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
    unit.name = 'Oathsworn'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 75
    put(unit.type_50.attacks, 4, 12)        # melee
    unit.type_50.displayed_attack = 12
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 20
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Oathsworn is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Oathsworn"
6900 "Create Oathsworn"
26900 "Create <b>Oathsworn</b> (<cost>)<br>\nHe will not leave the field before his lord.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Oathsworn"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Huskarl. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Huskarl by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 17

> **They ask:** How do I add a new unit for the Teutons?

**Vitruvius:** Gladly. Here is the **Halfbrother**, who fights for the Order without the white cloak. If you had something else in mind, say so.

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

---

### 18

> **They ask:** How do I add a new unit for the Vikings?

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Wolfskin**, he bites his shield before the battle. Name and numbers are easy to change.

I copy the Berserk and change:
- speed 1.05 → 1.15
- melee attack 12 → 16
- melee armour 1 → 0
- pierce armour 1 → 0
- price 65 food, 20 gold → 70 food, 30 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 692                    # Berserk, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 30}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[463].civ        # Chieftains belongs to the Vikings, so this is their number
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
    unit.name = 'Wolfskin'
    unit.enabled = 1 if number == owner else 0
    unit.speed = 1.15
    put(unit.type_50.attacks, 4, 16)        # melee
    unit.type_50.displayed_attack = 16
    put(unit.type_50.armours, 4, 0)         # melee
    unit.type_50.displayed_melee_armour = 0
    put(unit.type_50.armours, 3, 0)         # pierce
    unit.creatable.displayed_pierce_armour = 0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 14
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Wolfskin is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Wolfskin"
6900 "Create Wolfskin"
26900 "Create <b>Wolfskin</b> (<cost>)<br>\nHe bites his shield before the battle.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Wolfskin"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Berserk. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Berserk by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 19

> **They ask:** How do I make a unit "Camel Courier" that only the Saracens can train? It should be a very fast camel that sees far but fights badly.

**Vitruvius:** The **Camel Courier**, who brings the news before the enemy does. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

I copy the Camel Rider and change:
- hit points 100 → 70
- speed 1.45 → 1.65
- line of sight 5 → 9
- melee attack 6 → 4
- price 55 food, 60 gold → 45 food, 40 gold

It can be trained as soon as you have the building (Stable), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 329                    # Camel Rider, the unit we copy
STABLE = 101
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 45, GOLD: 40}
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
    unit.name = 'Camel Courier'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 70
    unit.speed = 1.65
    unit.line_of_sight = 9.0
    put(unit.type_50.attacks, 4, 4)         # melee
    unit.type_50.displayed_attack = 4
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Camel Courier is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Camel Courier"
6900 "Create Camel Courier"
26900 "Create <b>Camel Courier</b> (<cost>)<br>\nWho brings the news before the enemy does.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Camel Courier"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Camel Rider. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Camel Rider by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

[Next page](units_v1_02.md)
