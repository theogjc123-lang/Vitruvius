# Data mods for the whole game, page 1 of 2

### 1

> **They ask:** I want a mod where all units cost 50 percent less.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 0.5))

dat.save('changed.dat')
```

The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 2

> **They ask:** I want a mod where all units cost 100 percent more.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 2))

dat.save('changed.dat')
```

The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 3

> **They ask:** My script crashes at `dat.save` with a struct error.
>
> ```python
> cost.amount = cost.amount * 0.5
> ```

**Vitruvius:** The file wants a whole number there, and `35 * 0.5` is 17.5. Round it:

```python
cost.amount = max(1, round(cost.amount * 0.5))
```

The same is true for hit points, train time and research time. Speed, range, line of sight and work rate may have a fraction.

---

### 4

> **They ask:** Data mod: all buildings cost 50 percent more.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 1.5))

dat.save('changed.dat')
```

Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 5

> **They ask:** Make me a spreadsheet of all units and their costs from the data file

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

import csv

GOODS = {0: 'food', 1: 'wood', 2: 'stone', 3: 'gold'}
with open('units.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['id', 'name', 'hit points', 'speed', *GOODS.values()])
    for u in dat.civs[1].units:
        if u and u.creatable and u.type == 70:
            cost = {c.type: c.amount for c in u.creatable.resource_costs}
            w.writerow([u.id, u.name, u.hit_points, round(u.speed, 3), *(cost.get(g, 0) for g in GOODS)])
```

Open `units.csv` with any program for tables.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 6

> **They ask:** A relaxed mod for building beautiful cities. Nobody should run out of stuff.

**Vitruvius:** For a peaceful builder: full forests, fat sheep, cheap walls and houses. I call it **Plenty**:

1. Every tree holds 500 wood
2. Sheep and other herdables hold 3 times as much food
3. All buildings cost 50 percent less
4. Everyone begins with 1000 more food and wood

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. every tree holds 500 wood
for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 500

# 2. sheep and other herdables hold 3 times as much food
for unit in all_units():
    if unit.class_ == 58:                       # 58: sheep, turkeys, cows, goats ...
        for store in unit.resource_storages:
            if store.type == 0:
                store.amount *= 3

# 3. all buildings cost 50 percent less
for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.5))

# 4. everyone begins with 1000 more food and wood
for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 1000.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 1000.0),       # the same for wood
    ]

import json
from pathlib import Path

place = Path('Plenty')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Every tree holds 500 wood; sheep and other herdables hold 3 times as much food; all buildings cost 50 percent less; everyone begins with 1000 more food and wood', 'Title': 'Plenty'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Plenty` into `mods/local` and switch it on. All players need it.

**Good to know**
- A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.
- The food lies in a store on the animal itself. Mind that the animals belong to Gaia, people number 0, which is why `all_units` begins there.
- Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).
- The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

---

### 7

> **They ask:** I ran my script three times while testing and now the numbers are insane.

**Vitruvius:** The script has read its own result each time, and doubled what was already doubled. Always begin with the untouched file and save under another name:

```python
dat = DatFile.parse('original.dat')        # never written to
# ... your changes ...
dat.save('empires2_x2_p1.dat')
```

If the original is lost, take it again from the game. If you saved over that one as well, let Steam or the Xbox app repair the game files.

---

### 8

> **They ask:** I hate monks. and everything takes too long

**Vitruvius:** The temples fall silent, and the rest goes twice as fast. I call it **Godless**:

1. There are no Monks
2. All units take 50 percent less time to train
3. All research takes 50 percent less time

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. there are no Monks
for civ in dat.civs:
    civ.units[125].enabled = 0
for effect in dat.effects:                      # and no technology may bring them back
    effect.effect_commands = [c for c in effect.effect_commands if not (c.type == 2 and c.a == 125 and c.b == 1)]

# 2. all units take 50 percent less time to train
for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.5))

# 3. all research takes 50 percent less time
for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.5))

import json
from pathlib import Path

place = Path('Godless')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'There are no Monks; all units take 50 percent less time to train; all research takes 50 percent less time', 'Title': 'Godless'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Godless` into `mods/local` and switch it on. All players need it.

**Good to know**
- Without Monks nobody can carry relics. Say so in the description.
- If villagers should grow up as slowly as before, add `and unit.class_ != 4`.
- The ages come faster or slower with it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

---

### 9

> **They ask:** Can you write me a mod so that everything that moves is 20 percent slower?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.speed:
        unit.speed *= 0.8

dat.save('changed.dat')
```

Arrows do not become faster with it, so archers hit fast targets less often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 10

> **They ask:** I only know the name of a unit. How do I find its number in my data file?

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

WORD = 'sheep'
for u in dat.civs[0].units:
    if u and WORD.lower() in u.name.lower():
        print(u.id, u.name, '| class', u.class_, '| type', u.type)
```

The names inside the file are short names of the makers, such as SHEEPG or VMBAS. If you find nothing, try a part of the word, or ask me for the number.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 11

> **They ask:** I want a mod where all technologies cost 100 percent more.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 2))

dat.save('changed.dat')
```

The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 12

> **They ask:** I have the number of a unit. How do I find out which technologies change it?

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

UNIT = 4
kind = dat.civs[1].units[UNIT].class_
for number, tech in enumerate(dat.techs):
    if tech.effect_id < 0:
        continue
    for c in dat.effects[tech.effect_id].effect_commands:
        if c.type % 10 in (0, 2, 3, 4, 5) and c.type < 50 and (c.a == UNIT or c.type % 10 in (0, 4, 5) and c.a == -1 and c.b == kind):
            print(number, tech.name, '|', c.type, c.a, c.b, c.c, c.d)
```

A technology can name the unit itself or its whole class. In the second case the place of the unit holds -1, and the class stands behind it. The script finds both.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 13

> **They ask:** Can you write me a mod so that all units take 50 percent less time to train?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.5))

dat.save('changed.dat')
```

If villagers should grow up as slowly as before, add `and unit.class_ != 4`.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 14

> **They ask:** Data mod: villagers work 50 percent more quickly.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 1.5

dat.save('changed.dat')
```

A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 15

> **They ask:** I have a data mod by someone else without any description. What does it change?

**Vitruvius:** Lay it beside the untouched file of the same version of the game. Name the game's file `old.dat` and the mod's file `new.dat`:

```python
from genieutils.datfile import DatFile

old = DatFile.parse('old.dat')
new = DatFile.parse('new.dat')

def look(u):
    return {
        'name': u.name, 'hit points': u.hit_points, 'speed': round(u.speed or 0, 3), 'sight': u.line_of_sight, 'enabled': u.enabled,
        'attack': [(a.class_, a.amount) for a in u.type_50.attacks] if u.type_50 else None,
        'armour': [(a.class_, a.amount) for a in u.type_50.armours] if u.type_50 else None,
        'cost': [(c.type, c.amount) for c in u.creatable.resource_costs] if u.creatable else None,
    }

for a, b in zip(old.civs, new.civs):
    for number in range(max(len(a.units), len(b.units))):
        x = a.units[number] if number < len(a.units) else None
        y = b.units[number] if number < len(b.units) else None
        if not x or not y:
            if x or y:
                print(a.name, number, 'is new' if y else 'is gone', (y or x).name)
            continue
        p, q = look(x), look(y)
        for what in p:
            if p[what] != q[what]:
                print(a.name, number, y.name, '|', what, ':', p[what], '->', q[what])

for number in range(min(len(old.techs), len(new.techs))):
    x, y = old.techs[number], new.techs[number]
    p, q = [[(c.type, c.amount) for c in t.resource_costs] for t in (x, y)]
    if x.name != y.name or p != q:
        print('technology', number, x.name, '->', y.name, '|', p, '->', q)
if len(old.techs) != len(new.techs):
    print('technologies before and now:', len(old.techs), len(new.techs))
```

It compares the most important things, not all: effects of technologies, pictures and sounds are missing. If it prints nothing, the change must be in one of those.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 16

> **They ask:** Data mod: every tree holds 200 wood.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 200

dat.save('changed.dat')
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 17

> **They ask:** Can you write me a mod so that all units have 50 percent less hit points?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.hit_points > 1:
        unit.hit_points = min(32767, max(1, round(unit.hit_points * 0.5)))

dat.save('changed.dat')
```

The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 18

> **They ask:** Data mod: every technology can be researched 3 times.

**Vitruvius:** ```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def improves_a_unit(tech):
    return tech.effect_id >= 0 and any(c.type == 3 for c in dat.effects[tech.effect_id].effect_commands)
again = [t for t in dat.techs if t.repeatable and not improves_a_unit(t)]
for tech in again:
    dat.techs += [copy.deepcopy(tech) for _ in range(2)]

dat.save('changed.dat')
```

The idea is that of the published "3x Tech Mod", which also leaves out the technologies that turn one unit into another. Those work only once.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 19

> **They ask:** The game was updated. How do I see what they changed in the data file?

**Vitruvius:** Keep the data file from before the update. Name it `old.dat` and the one of today `new.dat`, and let this compare them:

```python
from genieutils.datfile import DatFile

old = DatFile.parse('old.dat')
new = DatFile.parse('new.dat')

def look(u):
    return {
        'name': u.name, 'hit points': u.hit_points, 'speed': round(u.speed or 0, 3), 'sight': u.line_of_sight, 'enabled': u.enabled,
        'attack': [(a.class_, a.amount) for a in u.type_50.attacks] if u.type_50 else None,
        'armour': [(a.class_, a.amount) for a in u.type_50.armours] if u.type_50 else None,
        'cost': [(c.type, c.amount) for c in u.creatable.resource_costs] if u.creatable else None,
    }

for a, b in zip(old.civs, new.civs):
    for number in range(max(len(a.units), len(b.units))):
        x = a.units[number] if number < len(a.units) else None
        y = b.units[number] if number < len(b.units) else None
        if not x or not y:
            if x or y:
                print(a.name, number, 'is new' if y else 'is gone', (y or x).name)
            continue
        p, q = look(x), look(y)
        for what in p:
            if p[what] != q[what]:
                print(a.name, number, y.name, '|', what, ':', p[what], '->', q[what])

for number in range(min(len(old.techs), len(new.techs))):
    x, y = old.techs[number], new.techs[number]
    p, q = [[(c.type, c.amount) for c in t.resource_costs] for t in (x, y)]
    if x.name != y.name or p != q:
        print('technology', number, x.name, '->', y.name, '|', p, '->', q)
if len(old.techs) != len(new.techs):
    print('technologies before and now:', len(old.techs), len(new.techs))
```

It compares the most important things, not all: effects of technologies, pictures and sounds are missing. If it prints nothing, the change must be in one of those.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 20

> **They ask:** What can a data mod not do?

**Vitruvius:** It can change **numbers and links**: costs, strength, speed, who trains what, what a technology does.

It cannot
- invent new **behaviour**. A unit can only do what some unit already does.
- change the **map**. That is the work of an `.rms` file.
- change how the **computer player** thinks. That is a `.per` file.
- write **names and descriptions**. Those are in the text files, in a mod of their own.
- bring new **pictures or sounds** by itself. It can only point to those that are there.

And all players must have it. If your idea needs only one map, XS inside the map is kinder, for nobody has to install anything.

---

### 21

> **They ask:** Can you write me a mod so that all units have 100 percent more hit points?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.hit_points > 1:
        unit.hit_points = min(32767, max(1, round(unit.hit_points * 2)))

dat.save('changed.dat')
```

The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 22

> **They ask:** I want really fast games, 20 minutes at most. Data mod please.

**Vitruvius:** For short games everything before the battle must shrink: gathering, training, research and the first minutes. I call it **Turbo**:

1. All units take 50 percent less time to train
2. All research takes 50 percent less time
3. Villagers work 100 percent more quickly
4. Everyone begins with 500 more food and wood

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. all units take 50 percent less time to train
for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.5))

# 2. all research takes 50 percent less time
for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.5))

# 3. villagers work 100 percent more quickly
for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 2

# 4. everyone begins with 500 more food and wood
for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 500.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 500.0),       # the same for wood
    ]

import json
from pathlib import Path

place = Path('Turbo')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All units take 50 percent less time to train; all research takes 50 percent less time; villagers work 100 percent more quickly; everyone begins with 500 more food and wood', 'Title': 'Turbo'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Turbo` into `mods/local` and switch it on. All players need it.

**Good to know**
- If villagers should grow up as slowly as before, add `and unit.class_ != 4`.
- The ages come faster or slower with it.
- A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.
- The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Good, but the first point is the wrong measure. Make it so that all units take 75 percent less time to train.

**Vitruvius:** Only the first part changes:

```python
# 1. all units take 75 percent less time to train
for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.25))
```

Run `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.

---

### 23

> **They ask:** Data mod: all buildings see 4 tiles farther.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for building in all_units(80):
    if building.line_of_sight:
        building.line_of_sight += 4

dat.save('changed.dat')
```

They only see farther. Their range stays.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 24

> **They ask:** Data mod: everyone begins with 200 more food and wood.

**Vitruvius:** ```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 200.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 200.0),       # the same for wood
    ]

dat.save('changed.dat')
```

The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 25

> **They ask:** Can you write me a mod so that every tree holds 300 wood?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 300

dat.save('changed.dat')
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 26

> **They ask:** Can you write me a mod so that all research takes 100 percent more time?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 2))

dat.save('changed.dat')
```

The ages come faster or slower with it.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 27

> **They ask:** big maps are boring because walking takes ages

**Vitruvius:** A fifth more speed is felt, and still looks natural. I call it **Long March**:

1. Everything that moves is 20 percent faster
2. All units take 50 percent less time to train

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. everything that moves is 20 percent faster
for unit in all_units(70):
    if unit.speed:
        unit.speed *= 1.2

# 2. all units take 50 percent less time to train
for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.5))

import json
from pathlib import Path

place = Path('Long March')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Everything that moves is 20 percent faster; all units take 50 percent less time to train', 'Title': 'Long March'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Long March` into `mods/local` and switch it on. All players need it.

**Good to know**
- Arrows do not become faster with it, so archers hit fast targets less often.
- If villagers should grow up as slowly as before, add `and unit.class_ != 4`.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Nice! One more thing: every tree holds 200 wood.

**Vitruvius:** Add this before `import json`:

```python
# 3. every tree holds 200 wood
for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 200
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Run `build.py` again and add the new rule to the `Description`.

---

### 28

> **They ask:** Data mod: all buildings cost 20 percent less.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.8))

dat.save('changed.dat')
```

Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 29

> **They ask:** My data mod stopped working after the last game update. What do I do?

**Vitruvius:** That is the usual fate. Mods are switched off by themselves after an update, and a data mod carries the **whole** data file, so yours still holds the numbers of the old version.

Do not just switch it on again. Instead:

1. Take the new `empires2_x2_p1.dat` from the game.
2. Run your build script on it again.
3. Play a short round against the computer.
4. Publish it with **Update Mod**.

If reading the new file fails, the update has probably changed its form. Then look for a newer `genieutils-py`: `pip install -U genieutils-py`.

You have no script, only the finished file? Then compare it with the old file of the game to see what you had changed, and write these changes as a script. You do it once, and the next update costs you a minute.

---

### 30

> **They ask:** I want sieges to be the heart of the game. Defenders should have a chance.

**Vitruvius:** The defender gets room, eyes and cheaper stone work. The attacker keeps what he has. I call it **Fortress**:

1. Buildings hold 2 times as many people inside
2. All buildings cost 20 percent less
3. All buildings see 2 tiles farther

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. buildings hold 2 times as many people inside
for building in all_units(80):
    if building.garrison_capacity:
        building.garrison_capacity = min(250, building.garrison_capacity * 2)

# 2. all buildings cost 20 percent less
for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.8))

# 3. all buildings see 2 tiles farther
for building in all_units(80):
    if building.line_of_sight:
        building.line_of_sight += 2

import json
from pathlib import Path

place = Path('Fortress')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Buildings hold 2 times as many people inside; all buildings cost 20 percent less; all buildings see 2 tiles farther', 'Title': 'Fortress'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Fortress` into `mods/local` and switch it on. All players need it.

**Good to know**
- More people inside can also mean more arrows outside. Play a siege before you publish it.
- Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).
- They only see farther. Their range stays.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Good, but the first point is the wrong measure. Make it so that buildings hold 3 times as many people inside.

**Vitruvius:** Only the first part changes:

```python
# 1. buildings hold 3 times as many people inside
for building in all_units(80):
    if building.garrison_capacity:
        building.garrison_capacity = min(250, building.garrison_capacity * 3)
```

Run `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.

---

### 31

> **They ask:** I want a mod where buildings hold 3 times as many people inside.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for building in all_units(80):
    if building.garrison_capacity:
        building.garrison_capacity = min(250, building.garrison_capacity * 3)

dat.save('changed.dat')
```

More people inside can also mean more arrows outside. Play a siege before you publish it.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 32

> **They ask:** Data mod: villagers work 25 percent more slowly.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 0.75

dat.save('changed.dat')
```

A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 33

> **They ask:** Can you write me a mod so that everyone begins with 500 more food and wood?

**Vitruvius:** ```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 500.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 500.0),       # the same for wood
    ]

dat.save('changed.dat')
```

The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 34

> **They ask:** Can you write me a mod so that foot archers shoot 1 tile farther?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units(70):
    if unit.class_ == 0:                        # 0: archers on foot
        unit.type_50.max_range += 1
        unit.type_50.displayed_range += 1

dat.save('changed.dat')
```

They need eyes for it: if the line of sight is smaller than the range, raise `line_of_sight` too.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 35

> **They ask:** how do i make it so that sheep and other herdables hold 2 times as much food

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

for unit in all_units():
    if unit.class_ == 58:                       # 58: sheep, turkeys, cows, goats ...
        for store in unit.resource_storages:
            if store.type == 0:
                store.amount *= 2

dat.save('changed.dat')
```

The food lies in a store on the animal itself. Mind that the animals belong to Gaia, people number 0, which is why `all_units` begins there.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 36

> **They ask:** Data mod: every technology can be researched 9 times.

**Vitruvius:** ```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def improves_a_unit(tech):
    return tech.effect_id >= 0 and any(c.type == 3 for c in dat.effects[tech.effect_id].effect_commands)
again = [t for t in dat.techs if t.repeatable and not improves_a_unit(t)]
for tech in again:
    dat.techs += [copy.deepcopy(tech) for _ in range(8)]

dat.save('changed.dat')
```

The idea is that of the published "3x Tech Mod", which also leaves out the technologies that turn one unit into another. Those work only once.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 37

> **They ask:** mod where tech matters more than army

**Vitruvius:** Cheap knowledge and dear soldiers: whoever studies first, wins. I call it **Scholars**:

1. All technologies cost 50 percent less
2. All research takes 50 percent less time
3. All units cost 50 percent more

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. all technologies cost 50 percent less
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.5))

# 2. all research takes 50 percent less time
for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.5))

# 3. all units cost 50 percent more
for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 1.5))

import json
from pathlib import Path

place = Path('Scholars')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All technologies cost 50 percent less; all research takes 50 percent less time; all units cost 50 percent more', 'Title': 'Scholars'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Scholars` into `mods/local` and switch it on. All players need it.

**Good to know**
- The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.
- The ages come faster or slower with it.
- The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Good, but the first point is the wrong measure. Make it so that all technologies cost 75 percent less.

**Vitruvius:** Only the first part changes:

```python
# 1. all technologies cost 75 percent less
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.25))
```

Run `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.

---

### 38

> **They ask:** First I gave all civs the same knight cost, then I doubled it in a loop. Now a knight costs a fortune!
>
> ```python
> cost = dat.civs[1].units[38].creatable.resource_costs
> for civ in dat.civs:
>     civ.units[38].creatable.resource_costs = cost
> for civ in dat.civs:
>     civ.units[38].creatable.resource_costs[0].amount *= 2
> ```

**Vitruvius:** All peoples now point to **one** price, not to equal prices. Your second loop doubles this one price again for each people.

Give each its own copy:

```python
import copy

for civ in dat.civs:
    civ.units[38].creatable.resource_costs = copy.deepcopy(cost)
```

Then the second loop does what you meant.

---

### 39

> **They ask:** Show me all technologies that cost more than 1000 in total

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for number, tech in enumerate(dat.techs):
    total = sum(c.amount for c in tech.resource_costs if 0 <= c.type <= 3)
    if total > 1000:
        print(total, number, tech.name)
```

Counted are only the four goods, 0 to 3. Empty places have the type -1.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 40

> **They ask:** I want a mod where there are no Monks.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for civ in dat.civs:
    civ.units[125].enabled = 0
for effect in dat.effects:                      # and no technology may bring them back
    effect.effect_commands = [c for c in effect.effect_commands if not (c.type == 2 and c.a == 125 and c.b == 1)]

dat.save('changed.dat')
```

Without Monks nobody can carry relics. Say so in the description.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 41

> **They ask:** Which units has my data file that no civ can train?

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for u in dat.civs[1].units:
    if u and u.type == 70 and (not u.creatable or all(p.unit_id < 0 for p in u.creatable.train_locations)):
        print(u.id, u.name)
```

Among them are heroes, units of the editor and the trades of the villagers. They are a treasure for modders: take one of them as a pattern instead of inventing a look.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 42

> **They ask:** I want a mod where all technologies cost 75 percent less.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.25))

dat.save('changed.dat')
```

The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 43

> **They ask:** make fights feel epic, units die way too fast

**Vitruvius:** Longer lives make longer battles. I let the units cost more, or the map would fill up and nobody would ever fall. I call it **Titans**:

1. All units have 100 percent more hit points
2. All buildings see 2 tiles farther
3. All units cost 50 percent more

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. all units have 100 percent more hit points
for unit in all_units(70):
    if unit.hit_points > 1:
        unit.hit_points = min(32767, max(1, round(unit.hit_points * 2)))

# 2. all buildings see 2 tiles farther
for building in all_units(80):
    if building.line_of_sight:
        building.line_of_sight += 2

# 3. all units cost 50 percent more
for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 1.5))

import json
from pathlib import Path

place = Path('Titans')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All units have 100 percent more hit points; all buildings see 2 tiles farther; all units cost 50 percent more', 'Title': 'Titans'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Titans` into `mods/local` and switch it on. All players need it.

**Good to know**
- The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.
- They only see farther. Their range stays.
- The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Nice! One more thing: every tree holds 200 wood.

**Vitruvius:** Add this before `import json`:

```python
# 4. every tree holds 200 wood
for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 200
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Run `build.py` again and add the new rule to the `Description`.

---

### 44

> **They ask:** a survival-ish mod. scarce, expensive, tough

**Vitruvius:** Everything costs more and comes more slowly. Each soldier is then worth saving. I call it **Hard Times**:

1. All units cost 100 percent more
2. Villagers work 25 percent more slowly
3. All buildings cost 50 percent more

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. all units cost 100 percent more
for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 2))

# 2. villagers work 25 percent more slowly
for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 0.75

# 3. all buildings cost 50 percent more
for building in all_units(80):                  # 80: buildings
    for cost in building.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 1.5))

import json
from pathlib import Path

place = Path('Hard Times')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All units cost 100 percent more; villagers work 25 percent more slowly; all buildings cost 50 percent more', 'Title': 'Hard Times'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Hard Times` into `mods/local` and switch it on. All players need it.

**Good to know**
- The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.
- A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.
- Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

---

### 45

> **They ask:** I just want a silly archer war mod for me and my brother

**Vitruvius:** Then the bow shall rule. The buildings see farther, so that you notice the arrows before they land. I call it **Archery Contest**:

1. Foot archers shoot 2 tiles farther
2. All units cost 25 percent less
3. All buildings see 4 tiles farther

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. foot archers shoot 2 tiles farther
for unit in all_units(70):
    if unit.class_ == 0:                        # 0: archers on foot
        unit.type_50.max_range += 2
        unit.type_50.displayed_range += 2

# 2. all units cost 25 percent less
for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 0.75))

# 3. all buildings see 4 tiles farther
for building in all_units(80):
    if building.line_of_sight:
        building.line_of_sight += 4

import json
from pathlib import Path

place = Path('Archery Contest')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Foot archers shoot 2 tiles farther; all units cost 25 percent less; all buildings see 4 tiles farther', 'Title': 'Archery Contest'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Archery Contest` into `mods/local` and switch it on. All players need it.

**Good to know**
- They need eyes for it: if the line of sight is smaller than the range, raise `line_of_sight` too.
- The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.
- They only see farther. Their range stays.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

---

[Next page](wholegame_v1_02.md)
