# New units: data mods, page 4 of 6

### 66

> **They ask:** make me a new unique unit for Aztecs

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Shorn One**, who has sworn never to step back. Name and numbers are easy to change.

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

---

### 67

> **They ask:** genieutils: which field holds the price of a unit?

**Vitruvius:** `unit.creatable.resource_costs`

Three entries of `type`, `amount` and `flag`. 0 is food, 1 wood, 2 stone, 3 gold. Change the amounts and leave other entries alone; they may be population.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 68

> **They ask:** I want a new unit for the Chinese, "Heavy Repeater": a faster shooting but weaker scorpion.

**Vitruvius:** The **Heavy Repeater**, many bolts and a patient crew.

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
dat.effects.append(Effect('Heavy Repeater', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[462])
tech.name, tech.effect_id = 'Heavy Repeater', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(SIEGE_WORKSHOP, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

I have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.

---

### 69

> **They ask:** My new unit has changed the Mameluke too. Both have 95 HP now!
>
> ```python
> unit = civ.units[BASE]
> civ.units.append(unit)
> unit.hit_points = 95
> ```

**Vitruvius:** You have put the **same** unit into the list a second time, not a copy. Whatever you do to one happens to the other.

```python
import copy

unit = copy.deepcopy(civ.units[BASE])
civ.units.append(unit)
unit.hit_points = 95
```

---

### 70

> **They ask:** I want the Samurai to be able to mount and become a Knight, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 291, 38              # Samurai, Knight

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

### 71

> **They ask:** I want the Long Swordsman to be able to mount and become a Knight, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 77, 38              # Long Swordsman, Knight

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

### 72

> **They ask:** I want a new unit for the Romans, "Speculator": a better scout.

**Vitruvius:** The **Speculator**, who sees and is not seen.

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
dat.effects.append(Effect('Speculator', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[883])
tech.name, tech.effect_id = 'Speculator', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(STABLE, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

I have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.

---

### 73

> **They ask:** When a Cavalier dies, a Militia should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 283, 74              # Cavalier, Militia

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the Cavalier himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 74

> **They ask:** Will the AI use my new unit?

**Vitruvius:** Do not count on it. A computer player trains what its script names, and no script knows your unit. If you write your own AI, you can name it there by its number. For a first test play the civilization yourself.

---

### 75

> **They ask:** I want a new unit for the Byzantines, "Border Spearman": a spearman with more HP.

**Vitruvius:** The **Border Spearman**, who sleeps with his boots on.

I copy the Spearman and change:
- hit points 45 → 60
- pierce armour 0 → 1
- price 35 food, 25 wood → 40 food, 30 wood

It can be trained as soon as you have the building (Barracks), in whatever age that is. If you want it later in the game, tell me from which age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 93                    # Spearman, the unit we copy
BARRACKS = 12
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 40, WOOD: 30}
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
    unit.name = 'Border Spearman'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 60
    put(unit.type_50.armours, 3, 1)         # pierce
    unit.creatable.displayed_pierce_armour = 1
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = BARRACKS, free[0], 22
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Border Spearman is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Border Spearman"
6900 "Create Border Spearman"
26900 "Create <b>Border Spearman</b> (<cost>)<br>\nWho sleeps with his boots on.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Border Spearman"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Spearman. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Spearman by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can I also put it on my random map, a few for each player at the start?

**Vitruvius:** Yes. The script prints its number at the end, `Border Spearman is unit ...`. Write that number into the map in place of 9999:

```
#const BORDER_SPEARMAN 9999
```

This line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:

```
create_object BORDER_SPEARMAN {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
}
```

These are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.

---

### 76

> **They ask:** I want a new unit for the Mongols, "Night Guard": a Mangudai with more HP but less speed.

**Vitruvius:** The **Night Guard**, whoever passes the tent after dusk is arrested.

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
dat.effects.append(Effect('Night Guard', [EffectCommand(2, new_id, 1, -1, 0.0)]))      # 2 with a 1: may be trained
tech = copy.deepcopy(dat.techs[487])
tech.name, tech.effect_id = 'Night Guard', len(dat.effects) - 1
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1
tech.resource_costs = (ResearchResourceCost(FOOD, 300, 1), ResearchResourceCost(GOLD, 200, 1), ResearchResourceCost(-1, -1, 0))
tech.research_locations = [ResearchLocation(CASTLE, 30, free[1], 0)]
tech.language_dll_name, tech.language_dll_description = 7900, 8900
tech.language_dll_help, tech.language_dll_tech_tree = 107900, 157900
dat.techs.append(tech)
```

I have set a fee of 300 food and 200 gold for the permission. The technology stands in the same building, one button further, and needs texts of its own from number 7900 on.

---

### 77

> **They ask:** I want to make a new unit

**Vitruvius:** Gladly. Tell me two things: **for which civilization**, and **which unit it should resemble most**.

The rest I can propose: name, strength, price and building. And we need a copy of your `empires2_x2_p1.dat` on a computer, for a new unit cannot be made in a map script alone.

---

### 78

> **They ask:** Houses should give 10 population instead of 5.

**Vitruvius:** What a building gives while it stands is in `resource_storages`. Type 4 is the room for population, and the flag 2 means "given, and taken away again when it is lost".

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
HOUSE = 70
HEADROOM, WHILE_IT_STANDS = 4, 2

for civ in dat.civs:
    house = civ.units[HOUSE]
    if house is not None:
        for store in house.resource_storages:
            if store.type == HEADROOM and store.flag == WHILE_IT_STANDS:
                store.amount = 10

dat.save('changed.dat')
```

I know the two numbers from the mod "Rewarding Snipes" by HSZemi, where a cart gives 50 in this way. If nothing changes in your game, print `house.resource_storages` and look what stands there. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 79

> **They ask:** When a Cataphract dies, a Spearman should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 40, 93              # Cataphract, Spearman

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the Cataphract himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 80

> **They ask:** Where in the data file is the attack of a unit? I use genieutils-py.

**Vitruvius:** `unit.type_50.attacks`

A list, one entry for each class: 4 melee, 3 pierce, and the bonuses, such as 8 against cavalry. The number on the screen is another field, `displayed_attack`.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 81

> **They ask:** Why does every civilization have to get the new unit if only one can train it?

**Vitruvius:** Because a unit has no name that the game knows, only a place in a list. Each civilization has its own list, and place 282 must mean the Mameluke in all of them. If one list grows by one and the others do not, they no longer agree. All published mods that add a unit therefore add it everywhere.

So: all have it, one may train it.

---

### 82

> **They ask:** Where in the data file is the garrison space of a unit? I use genieutils-py.

**Vitruvius:** `unit.garrison_capacity`

How many may go inside. Whether they are allowed at all is another question, answered by the tasks of the unit.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 83

> **They ask:** data mod, Turks, a Janissary with armour, trained at the Castle

**Vitruvius:** The **Solak**, the bodyguard, who walks beside the sultan. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 84

> **They ask:** What is the best unit to copy for my new unit?

**Vitruvius:** The one that **moves and fights** most like yours, not the one with the nearest numbers. Numbers are changed in a minute. How a unit walks, shoots, gathers or builds is hard to change.

- an archer on a horse: the Cavalry Archer, 39
- a foot soldier: the Man-at-Arms, 75, or a unique one
- a rider: the Knight, 38
- an engine that throws: the Mangonel, 280
- someone who heals: the Monk, 125

---

### 85

> **They ask:** New unit for the Lithuanians please, called "Forest Lancer": a light, fast knight.

**Vitruvius:** The **Forest Lancer**, who rides where there is no road. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 86

> **They ask:** Can Transport Ships fly over land?

**Vitruvius:** In the mod "Flying Dutchman" by HSZemi they do:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
TRANSPORT = 545

for civ in dat.civs:
    ship = civ.units[TRANSPORT]
    if ship is not None:
        ship.fly_mode = 1
        ship.terrain_restriction = 0        # may go anywhere
        ship.collision_size_x = ship.collision_size_y = ship.collision_size_z = 0

dat.save('changed.dat')
```

`terrain_restriction` chooses a table that says where a unit may go, and table 0 allows everything. The size of zero is probably there so that it does not get stuck on trees and houses. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 87

> **They ask:** Where in the data file is the armour of a unit? I use genieutils-py.

**Vitruvius:** `unit.type_50.armours`

A list by class, as with the attacks. For the screen there are `unit.type_50.displayed_melee_armour` and `unit.creatable.displayed_pierce_armour`, in two different places.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 88

> **They ask:** data mod, Malians, an archer with more range, trained at the Archery Range

**Vitruvius:** The **Gold Coast Archer**, whose bow is worth less than his bracelet. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 89

> **They ask:** How do I add a new unit for the Ethiopians?

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Lion Blade**, with the mane on his shoulders. Name and numbers are easy to change.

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

---

### 90

> **They ask:** How do I add a new unit for the Huns?

**Vitruvius:** Gladly. Here is the **Ring Rider**, who circles the herd and the enemy alike. If you had something else in mind, say so.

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

---

### 91

> **They ask:** I want a new unit for the Lithuanians, "Forest Lancer": a light, fast knight.

**Vitruvius:** The **Forest Lancer**, who rides where there is no road.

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

> **They ask:** Can I also put it on my random map, a few for each player at the start?

**Vitruvius:** Yes. The script prints its number at the end, `Forest Lancer is unit ...`. Write that number into the map in place of 9999:

```
#const FOREST_LANCER 9999
```

This line goes to the top. And this goes into `<OBJECTS_GENERATION>`, behind the Town Centers:

```
create_object FOREST_LANCER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 10
}
```

These are lines for your own map, not a whole one. Two warnings. Without the data mod the number is empty or belongs to something else, so say in the name of the map that it needs the mod. And after an update of the game the script may print another number, for the makers add units too. Then the map must change with it.

---

### 92

> **They ask:** My new unit does not appear in the technology tree.

**Vitruvius:** The tree is drawn from another file, `civTechTrees.json`, which lies beside the data file. The unit works without standing in it. How to add it there I cannot tell you reliably, so I would rather not guess. Mention the unit in the description of your mod.

---

[Next page](units_v1_05.md)
