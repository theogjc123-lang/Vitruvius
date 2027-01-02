# New units: data mods, page 5 of 6

### 93

> **They ask:** I want a new unit for the Italians, "Bridge Guard": a crossbowman with armour.

**Vitruvius:** The **Bridge Guard**, paid by the day, and the day is long.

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

> **They ask:** Can it look different from the Crossbowman?

**Vitruvius:** Yes, it can borrow the pictures of another unit. I take the Longbowman, number 8. Put this inside the loop, directly above `place = ...`:

```python
    LOOK = 8                    # Longbowman
    other = civ.units[LOOK]
    unit.icon_id = other.icon_id
    unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
    unit.damage_graphics = copy.deepcopy(other.damage_graphics)
    unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
    unit.type_50.attack_graphic = other.type_50.attack_graphic
    unit.dead_unit_id = other.dead_unit_id        # the body that remains
```

Choose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the Crossbowman.

---

### 94

> **They ask:** I want a new unit for the Persians, "Shield Rider": a heavy rider who is good against infantry.

**Vitruvius:** The **Shield Rider**, a wall that gallops.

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

> **They ask:** Splendid. And an elite version in the Imperial Age?

**Vitruvius:** Gladly: 140 hit points and 11 attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:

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
    elite.name, elite.enabled = 'Elite Shield Rider', 0
    elite.hit_points = 140
    for attack in elite.type_50.attacks:
        if attack.class_ == 4:
            attack.amount = elite.type_50.displayed_attack = 11

dat.effects.append(Effect('Elite Shield Rider', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[488])
tech.name, tech.effect_id = 'Elite Shield Rider', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(CASTLE, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

The name of the technology is a text of its own, for example `7900 "Elite Shield Rider"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite Shield Rider".

---

### 95

> **They ask:** I want a new unit for the Goths, "Oathsworn": a stronger Huskarl, but slower to train.

**Vitruvius:** The **Oathsworn**, he will not leave the field before his lord.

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

> **They ask:** Splendid. And an elite version in the Imperial Age?

**Vitruvius:** Gladly: 90 hit points and 14 attack, for 800 food and 600 gold. It needs a second copy and a technology that turns the one into the other. Put these lines at the top, under the first `from genieutils`:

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
    elite.name, elite.enabled = 'Elite Oathsworn', 0
    elite.hit_points = 90
    for attack in elite.type_50.attacks:
        if attack.class_ == 4:
            attack.amount = elite.type_50.displayed_attack = 14

dat.effects.append(Effect('Elite Oathsworn', [
    EffectCommand(3, new_id, elite_id, -1, -1.0),      # all of them become the elite version
    EffectCommand(2, elite_id, 1, -1, 0.0),            # and that one may now be trained
]))
tech = copy.deepcopy(dat.techs[16])
tech.name, tech.effect_id = 'Elite Oathsworn', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
tech.resource_costs = (ResearchResourceCost(FOOD, 800, 1), ResearchResourceCost(GOLD, 600, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(CASTLE, 50, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

The name of the technology is a text of its own, for example `7900 "Elite Oathsworn"`. And the elite unit still bears the name of the first: give `elite.language_dll_name` a free number too if it shall be called "Elite Oathsworn".

---

### 96

> **They ask:** Can you design a new unit for the Lithuanians? Surprise me.

**Vitruvius:** Gladly. Here is the **Forest Lancer**, who rides where there is no road. If you had something else in mind, say so.

I copy the Knight and change:
- hit points 100 → 90
- speed 1.35 → 1.45
- melee armour 2 → 1
- price 60 food, 75 gold → 60 food, 65 gold

It can be trained as soon as you have the building (Stable), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 38                    # Knight, the unit we copy
STABLE = 101
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 60, GOLD: 65}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[691].civ        # Hill Forts belongs to the Lithuanians, so this is their number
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
    unit.name = 'Forest Lancer'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 90
    unit.speed = 1.45
    put(unit.type_50.armours, 4, 1)         # melee
    unit.type_50.displayed_melee_armour = 1
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 30
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Forest Lancer is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Forest Lancer"
6900 "Create Forest Lancer"
26900 "Create <b>Forest Lancer</b> (<cost>)<br>\nWho rides where there is no road.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Forest Lancer"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Knight. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Knight by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 97

> **They ask:** I want a new unit for the Huns, "Ring Rider": a light rider who hurts villagers and archers.

**Vitruvius:** The **Ring Rider**, who circles the herd and the enemy alike.

I copy the Scout Cavalry and change:
- hit points 45 → 55
- melee attack 3 → 6
- attack against archers 0 → 4
- price 80 food → 95 food

It can be trained as soon as you have the building (Stable), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 448                    # Scout Cavalry, the unit we copy
STABLE = 101
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 95}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[483].civ        # Marauders belongs to the Huns, so this is their number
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
    unit.name = 'Ring Rider'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 55
    put(unit.type_50.attacks, 4, 6)         # melee
    unit.type_50.displayed_attack = 6
    put(unit.type_50.attacks, 15, 4)        # archers
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 30
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Ring Rider is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Ring Rider"
6900 "Create Ring Rider"
26900 "Create <b>Ring Rider</b> (<cost>)<br>\nWho circles the herd and the enemy alike.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Ring Rider"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Scout Cavalry. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Scout Cavalry by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I also put it on my random map, a few for each player at the start?

**Vitruvius:** Yes. The script prints its number at the end, `Ring Rider is unit ...`. Write that number into the map in place of 9999:

```
#const RING_RIDER 9999
```

This line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:

```
create_object RING_RIDER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
}
```

These are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.

---

### 98

> **They ask:** What is the difference between unit.name and the name I see in the game?

**Vitruvius:** `unit.name` is a note for modders. The player sees the text with the number in `unit.language_dll_name`. Usually the texts of a unit belong together:

| In the data file | In the text file | For |
|---|---|---|
| N | N | name |
| N + 1000 | N + 1000 | "Create ..." |
| N + 100000 | N + 21000 | the long description |
| N + 150000 | N + 10000 | hotkey text |

For the game's own units N lies mostly between 5000 and 5999.

---

### 99

> **They ask:** data mod, Romans, a better scout, trained at the Stable

**Vitruvius:** The **Speculator**, who sees and is not seen. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

I copy the Scout Cavalry and change:
- speed 1.2 → 1.5
- line of sight 4 → 9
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
owner = dat.techs[883].civ        # Ballistas belongs to the Romans, so this is their number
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
    unit.name = 'Speculator'
    unit.enabled = 1 if number == owner else 0
    unit.speed = 1.5
    unit.line_of_sight = 9.0
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = STABLE, free[0], 30
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Speculator is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Speculator"
6900 "Create Speculator"
26900 "Create <b>Speculator</b> (<cost>)<br>\nWho sees and is not seen.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Speculator"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Scout Cavalry. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Scout Cavalry by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 100

> **They ask:** The new unit should only exist for the Saracens, so I only added it to them.
>
> ```python
> saracens = dat.civs[owner]
> saracens.units.append(unit)
> ```

**Vitruvius:** Add it to **every** civilization, and let only the Saracens train it. A unit's number is its place in the list, and the lists of all civilizations must be equally long. Every published mod that adds a unit gives it to all.

```python
for number, civ in enumerate(dat.civs):
    unit = copy.deepcopy(civ.units[BASE])
    civ.units.append(unit)
    if unit is None:
        continue
    unit.enabled = 1 if number == owner else 0
```

---

### 101

> **They ask:** The Italians should get a second unique unit.

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Bridge Guard**, paid by the day, and the day is long. Name and numbers are easy to change.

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

### 102

> **They ask:** I want a new unit for the Ethiopians, "Lion Blade": a Shotel Warrior who lives longer.

**Vitruvius:** The **Lion Blade**, with the mane on his shoulders.

I copy the Shotel Warrior and change:
- hit points 45 → 60
- seconds to train 8 → 11
- melee armour 0 → 1
- pierce armour 0 → 1
- price 50 food, 30 gold → 60 food, 35 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 1016                    # Shotel Warrior, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 60, GOLD: 35}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[574].civ        # Royal Heirs belongs to the Ethiopians, so this is their number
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
    unit.name = 'Lion Blade'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 60
    put(unit.type_50.armours, 4, 1)         # melee
    unit.type_50.displayed_melee_armour = 1
    put(unit.type_50.armours, 3, 1)         # pierce
    unit.creatable.displayed_pierce_armour = 1
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 11
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Lion Blade is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Lion Blade"
6900 "Create Lion Blade"
26900 "Create <b>Lion Blade</b> (<cost>)<br>\nWith the mane on his shoulders.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Lion Blade"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Shotel Warrior. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Shotel Warrior by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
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

### 103

> **They ask:** I want a new unit for the Vikings, "Wolfskin": a Berserk with much attack and no armour.

**Vitruvius:** The **Wolfskin**, he bites his shield before the battle.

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

> **They ask:** Does it get the upgrades of the Berserk?

**Vitruvius:** Only those meant for a whole class of units. Where an effect names unit 692, it means exactly that one. This block gives every such command a twin for the Wolfskin. Put it directly above `dat.save`:

```python
# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)
```

`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the Berserk would also swallow your Wolfskin.

---

### 104

> **They ask:** I want a new unit for the Koreans, "River Lancer": a cavalry archer with longer range.

**Vitruvius:** The **River Lancer**, who shoots across the water.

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
dat.effects.append(Effect('River Lancer', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[486])
tech.name, tech.effect_id = 'River Lancer', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(ARCHERY_RANGE, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

I have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.

---

### 105

> **They ask:** I want a new unit for the Britons, "Forester": a crossbowman with longer range but fewer HP.

**Vitruvius:** The **Forester**, he knows every tree, and every deer.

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

> **They ask:** Can I also put it on my random map, a few for each player at the start?

**Vitruvius:** Yes. The script prints its number at the end, `Forester is unit ...`. Write that number into the map in place of 9999:

```
#const FORESTER 9999
```

This line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:

```
create_object FORESTER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
}
```

These are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.

---

### 106

> **They ask:** I want a new unit for the Aztecs, "Shorn One": a Jaguar Warrior with more HP and attack.

**Vitruvius:** The **Shorn One**, who has sworn never to step back.

I copy the Jaguar Warrior and change:
- hit points 65 → 80
- seconds to train 12 → 16
- melee attack 15 → 17
- price 60 food, 30 gold → 70 food, 40 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 725                    # Jaguar Warrior, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 70, GOLD: 40}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[460].civ        # Atlatl belongs to the Aztecs, so this is their number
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
    unit.name = 'Shorn One'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 80
    put(unit.type_50.attacks, 4, 17)        # melee
    unit.type_50.displayed_attack = 17
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 16
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Shorn One is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Shorn One"
6900 "Create Shorn One"
26900 "Create <b>Shorn One</b> (<cost>)<br>\nWho has sworn never to step back.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Shorn One"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Jaguar Warrior. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Jaguar Warrior by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I also put it on my random map, a few for each player at the start?

**Vitruvius:** Yes. The script prints its number at the end, `Shorn One is unit ...`. Write that number into the map in place of 9999:

```
#const SHORN_ONE 9999
```

This line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:

```
create_object SHORN_ONE {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
}
```

These are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.

---

### 107

> **They ask:** genieutils: which field holds the speed of a unit?

**Vitruvius:** `unit.speed`

In tiles per second. The Knight has 1.35, the Militia 0.9.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 108

> **They ask:** unit icon in the dat with Python?

**Vitruvius:** `unit.icon_id`

The small picture on the button. The figure on the map has fields of its own, such as `standing_graphic`.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

[Next page](units_v1_06.md)
