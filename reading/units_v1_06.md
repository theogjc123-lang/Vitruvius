# New units: data mods, page 6 of 6

### 109

> **They ask:** I want a new unit for the Japanese, "Ronin": a Samurai with more attack and less armour.

**Vitruvius:** The **Ronin**, a man without a lord, and without mercy.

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

> **They ask:** Does it get the upgrades of the Samurai?

**Vitruvius:** Only those meant for a whole class of units. Where an effect names unit 291, it means exactly that one. This block gives every such command a twin for the Ronin. Put it directly above `dat.save`:

```python
# every command that names the BASE gets a twin for the new unit
for effect in dat.effects:
    for command in list(effect.effect_commands):
        if command.type in (0, 4, 5, 10, 14, 15) and command.a == BASE and command.b == -1:
            twin = copy.deepcopy(command)
            twin.a = new_id
            effect.effect_commands.append(twin)
```

`list(...)` is necessary: one must not lengthen a list while walking through it. I leave out the commands that turn one unit into another (type 3). Otherwise an upgrade of the Samurai would also swallow your Ronin.

---

### 110

> **They ask:** When a Mameluke dies, an Archer should climb out and fight on. Data mod.

**Vitruvius:** `dead_unit_id` is the unit that appears when one dies, normally a dead body. It may just as well be a living one:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
RIDER, MAN = 282, 4              # Mameluke, Archer

for civ in dat.civs:
    if civ.units[RIDER] is not None:
        civ.units[RIDER].dead_unit_id = MAN

dat.save('changed.dat')
```

Only the Mameluke himself does this. His upgrades are units of their own; repeat the lines for their numbers. The published mod "Matryoshka Mod" by HSZemi does it in this way. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 111

> **They ask:** I want a new unit for the Turks, "Solak": a Janissary with armour.

**Vitruvius:** The **Solak**, the bodyguard, who walks beside the sultan.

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

> **They ask:** I do not want it to look like the Janissary. Could it look like a Hand Cannoneer?

**Vitruvius:** Yes, it can borrow the pictures of another unit. I take the Hand Cannoneer, number 5. Put this inside the loop, directly above `place = ...`:

```python
    LOOK = 5                    # Hand Cannoneer
    other = civ.units[LOOK]
    unit.icon_id = other.icon_id
    unit.standing_graphic, unit.dying_graphic, unit.undead_graphic = other.standing_graphic, other.dying_graphic, other.undead_graphic
    unit.damage_graphics = copy.deepcopy(other.damage_graphics)
    unit.dead_fish.walking_graphic, unit.dead_fish.running_graphic = other.dead_fish.walking_graphic, other.dead_fish.running_graphic
    unit.type_50.attack_graphic = other.type_50.attack_graphic
    unit.dead_unit_id = other.dead_unit_id        # the body that remains
```

Choose a unit that moves and fights in the same manner. A foot soldier with the pictures of a rider would shoot from the wrong height, and keep the small body of a man. The voice remains that of the Janissary.

---

### 112

> **They ask:** New unit for the Mongols please, called "Night Guard": a Mangudai with more HP but less speed.

**Vitruvius:** The **Night Guard**, whoever passes the tent after dusk is arrested. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 113

> **They ask:** How do I take the Mangonel out of the game with a data mod?

**Vitruvius:** Switch it off twice: for the beginning, and wherever a technology would switch it on.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
UNIT = 280                         # Mangonel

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

Upgrades of the Mangonel are units of their own. If the game gives them in another way, they must be treated likewise. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 114

> **They ask:** I want the Crossbowman to be able to mount and become a Cavalry Archer, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 24, 39              # Crossbowman, Cavalry Archer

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

### 115

> **They ask:** How do I add a new unit for the Franks?

**Vitruvius:** A proposal: the **Gendarme**, iron from crest to hoof.

I copy the Knight and change:
- hit points 100 → 130
- speed 1.35 → 1.3
- seconds to train 30 → 32
- melee attack 10 → 12
- melee armour 2 → 3
- pierce armour 2 → 3
- price 60 food, 75 gold → 85 food, 95 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 38                    # Knight, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 85, GOLD: 95}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[83].civ         # Bearded Axe belongs to the Franks, so this is their number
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
    unit.name = 'Gendarme'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 130
    unit.speed = 1.3
    put(unit.type_50.attacks, 4, 12)        # melee
    unit.type_50.displayed_attack = 12
    put(unit.type_50.armours, 4, 3)         # melee
    unit.type_50.displayed_melee_armour = 3
    put(unit.type_50.armours, 3, 3)         # pierce
    unit.creatable.displayed_pierce_armour = 3
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 32
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Gendarme is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Gendarme"
6900 "Create Gendarme"
26900 "Create <b>Gendarme</b> (<cost>)<br>\nIron from crest to hoof.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Gendarme"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Knight. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Knight by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
4. Everyone in a multiplayer game needs both mods.

I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 116

> **They ask:** `AttributeError: 'NoneType' object has no attribute 'hit_points'` when I change units in all civs
>
> ```python
> for civ in dat.civs:
>     civ.units[38].hit_points += 20
> ```

**Vitruvius:** Not every civilization has an entry for every unit. Where there is none, the list holds `None`. Step over it:

```python
for civ in dat.civs:
    unit = civ.units[38]
    if unit is None:
        continue
    unit.hit_points += 20
```

---

### 117

> **They ask:** Can you design a new unit for the Magyars? Surprise me.

**Vitruvius:** Gladly. Here is the **Black Rider**, paid on time, and therefore loyal. If you had something else in mind, say so.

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

---

### 118

> **They ask:** I want the Skirmisher to be able to mount and become a Cavalry Archer, and back again.

**Vitruvius:** The game can already do that; the Ratha of the Bengalis changes its form. Two fields are enough:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOT, HORSE = 7, 39              # Skirmisher, Cavalry Archer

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

### 119

> **They ask:** How do I make a unit "Shorn One" that only the Aztecs can train? It should be a Jaguar Warrior with more HP and attack.

**Vitruvius:** The **Shorn One**, who has sworn never to step back. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 120

> **They ask:** make me a new unique unit for Khmer

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Royal Scout**, who counts the elephants of the others. Name and numbers are easy to change.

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

---

### 121

> **They ask:** genieutils: which field holds the availability at the start of a unit?

**Vitruvius:** `unit.enabled`

1 means it is there from the beginning, 0 that a technology must allow it. The building must stand in both cases.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 122

> **They ask:** How do I take the Spearman out of the game with a data mod?

**Vitruvius:** Switch it off twice: for the beginning, and wherever a technology would switch it on.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
UNIT = 93                         # Spearman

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

Upgrades of the Spearman are units of their own. If the game gives them in another way, they must be treated likewise. I have run the script on a small stand-in for the data file, not on yours, and not in the game.

---

### 123

> **They ask:** genieutils: which field holds the name on the screen of a unit?

**Vitruvius:** `unit.language_dll_name`

This is not a name but the **number** of a text. `unit.name` is only for us modders.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 124

> **They ask:** unit time between two attacks in the dat with Python?

**Vitruvius:** `unit.type_50.reload_time`

In seconds, so **smaller is faster**. `displayed_reload_time` is the number for the eyes.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 125

> **They ask:** Should I add the new unit to unit_headers as well?

**Vitruvius:** For Definitive Edition I would leave that list alone. The published mods by HSZemi that add units only lengthen the unit lists of the civilizations, and Advanced Genie Editor lengthens the headers only for older versions of the game. In DE each unit carries its tasks itself, in `unit.bird.tasks`.

---

### 126

> **They ask:** unit accuracy in the dat with Python?

**Vitruvius:** `unit.type_50.accuracy_percent`

In percent, 0 to 100, for those who shoot.

Every civilization has its own copy of each unit, so go through `dat.civs`, and mind that an entry may be `None`.

---

### 127

> **They ask:** I want a new unit for the Franks, "Gendarme": a heavy knight from the Castle.

**Vitruvius:** The **Gendarme**, iron from crest to hoof.

I copy the Knight and change:
- hit points 100 → 130
- speed 1.35 → 1.3
- seconds to train 30 → 32
- melee attack 10 → 12
- melee armour 2 → 3
- pierce armour 2 → 3
- price 60 food, 75 gold → 85 food, 95 gold

It stands ready as soon as you have a Castle, and a Castle needs the Castle Age.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.unit import AttackOrArmor

dat = DatFile.parse('empires2_x2_p1.dat')
BASE = 38                    # Knight, the unit we copy
CASTLE = 82
FOOD, WOOD, STONE, GOLD = range(4)
COST = {FOOD: 85, GOLD: 95}
TEXT = 5900                    # check that this number is free, see below
owner = dat.techs[83].civ         # Bearded Axe belongs to the Franks, so this is their number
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
    unit.name = 'Gendarme'
    unit.enabled = 1 if number == owner else 0
    unit.hit_points = 130
    unit.speed = 1.3
    put(unit.type_50.attacks, 4, 12)        # melee
    unit.type_50.displayed_attack = 12
    put(unit.type_50.armours, 4, 3)         # melee
    unit.type_50.displayed_melee_armour = 3
    put(unit.type_50.armours, 3, 3)         # pierce
    unit.creatable.displayed_pierce_armour = 3
    for cost in unit.creatable.resource_costs:
        cost.amount = COST.get(cost.type, cost.amount)
    place = unit.creatable.train_locations[0]
    place.unit_id, place.button_id, place.train_time = CASTLE, free[0], 32
    unit.creatable.train_locations = [place]
    unit.language_dll_name, unit.language_dll_creation = TEXT, TEXT + 1000
    unit.language_dll_help, unit.language_dll_hotkey_text = TEXT + 100000, TEXT + 150000

dat.save('changed.dat')
print('Gendarme is unit', new_id)
```

**Where things go.** Make **two** mod folders in `mods/local`, one for the data and one for the words. The modders' guide warns that a data mod and another kind of mod in one folder seem not to work together.

- first folder, `resources/_common/dat/empires2_x2_p1.dat`: your `changed.dat`, with this name
- second folder, `resources/en/strings/key-value/key-value-modded-strings-utf8.txt`: the words

```text
5900 "Gendarme"
6900 "Create Gendarme"
26900 "Create <b>Gendarme</b> (<cost>)<br>\nIron from crest to hoof.<br>\n<hp> <attack> <armor> <piercearmor> <range>"
15900 "Create Gendarme"
```

**Before you trust it**
1. Look in `key-value-strings-utf8.txt` of the game whether 5900, 6900, 15900 and 26900 are free. If not, choose another `TEXT`.
2. It looks and sounds like the Knight. New pictures are work of their own; borrowing those of another unit is easy.
3. Technologies that name the Knight by its number do not reach the new unit. Those for a whole class, such as all cavalry, do.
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

### 128

> **They ask:** How do I add a new unit for the Celts?

**Vitruvius:** With pleasure. You leave the choice to me, so I propose the **Gallowglass**, a hired axe from the western isles. Name and numbers are easy to change.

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

---

### 129

> **They ask:** How do I make a unit "Ring Rider" that only the Huns can train? It should be a light rider who hurts villagers and archers.

**Vitruvius:** The **Ring Rider**, who circles the herd and the enemy alike. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

### 130

> **They ask:** New unit for the Byzantines please, called "Border Spearman": a spearman with more HP.

**Vitruvius:** The **Border Spearman**, who sleeps with his boots on. One does not build a unit from nothing: one copies the nearest relative and changes what is different.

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

---

[Back to the list](README.md)
