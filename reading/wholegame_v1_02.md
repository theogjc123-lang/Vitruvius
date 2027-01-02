# Data mods for the whole game, page 2 of 2

### 46

> **They ask:** How can I see which civilizations differ in a unit? Like, who has a stronger knight from the start.

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

UNIT = 38
for civ in dat.civs:
    u = civ.units[UNIT]
    if u:
        print(civ.name, '|', u.hit_points, 'hp', '| speed', round(u.speed, 3), '| cost', [(c.type, c.amount) for c in u.creatable.resource_costs if c.type >= 0])
```

Mind what this does not show: most bonuses are added later by hidden technologies and by the effect for the beginning. If all lines are alike, that does not mean that all knights are alike in a game.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 47

> **They ask:** Can you write me a mod so that all units take 75 percent less time to train?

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
            place.train_time = max(1, round(place.train_time * 0.25))

dat.save('changed.dat')
```

If villagers should grow up as slowly as before, add `and unit.class_ != 4`.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 48

> **They ask:** Can you write me a mod so that all units take 50 percent more time to train?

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
            place.train_time = max(1, round(place.train_time * 1.5))

dat.save('changed.dat')
```

If villagers should grow up as slowly as before, add `and unit.class_ != 4`.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 49

> **They ask:** I want to make a mod that changes the whole game but I have no idea what

**Vitruvius:** Then begin with the feeling, not with the numbers. Which of these would you like to play tonight?

- **Turbo:** everything goes twice as fast, over in half an hour.
- **Titans:** soldiers live long, battles last.
- **Plenty:** full forests, cheap buildings, time for beautiful cities.
- **Madness:** every technology nine times.

Name one, and I will write it whole. Three or four rules are enough. With ten nobody can tell why he lost.

---

### 50

> **They ask:** how do i make it so that buildings hold 2 times as many people inside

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
        building.garrison_capacity = min(250, building.garrison_capacity * 2)

dat.save('changed.dat')
```

More people inside can also mean more arrows outside. Play a siege before you publish it.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 51

> **They ask:** Should I use a script or Advanced Genie Editor for my data mod?

**Vitruvius:** The editor is good for looking. You see every field, and for one or two numbers it is the quickest way.

The script is better as soon as
- many units change at once,
- you want to know in a month what you did,
- the game gets an update. Then you run it again, while in the editor you begin anew.

Use both: look in the editor, write in the script. The makers of several well known mods build them with scripts for just this reason.

---

### 52

> **They ask:** Data mod: all buildings see 2 tiles farther.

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
        building.line_of_sight += 2

dat.save('changed.dat')
```

They only see farther. Their range stays.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 53

> **They ask:** I gave everything 500 times the hit points and the script does not save.
>
> ```python
> unit.hit_points = unit.hit_points * 500
> ```

**Vitruvius:** The number of hit points ends at 32767, and a Knight with 100 would have 50000. Set a limit:

```python
unit.hit_points = min(32767, unit.hit_points * 500)
```

Even that is too much for play. A unit that goes over the limit during the game, through a technology, may fall dead at once. 10 times is already absurd enough.

---

### 54

> **They ask:** Can you write me a mod so that everything that moves is 50 percent faster?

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
        unit.speed *= 1.5

dat.save('changed.dat')
```

Arrows do not become faster with it, so archers hit fast targets less often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 55

> **They ask:** I halved all unit costs and now I can train way more units than the population limit.
>
> ```python
> for cost in unit.creatable.resource_costs:
>     if cost.amount > 0:
>         cost.amount = round(cost.amount * 0.5)
> ```

**Vitruvius:** The place in the population is a cost like the others, of type 4. You have halved 1, and Python rounds 0.5 to 0. So I suspect your units now ask for no place at all.

Touch only the four goods:

```python
for cost in unit.creatable.resource_costs:
    if 0 <= cost.type <= 3 and cost.amount > 0:
        cost.amount = max(1, round(cost.amount * 0.5))
```

---

### 56

> **They ask:** Data mod: sheep and other herdables hold 3 times as much food.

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
                store.amount *= 3

dat.save('changed.dat')
```

The food lies in a store on the animal itself. Mind that the animals belong to Gaia, people number 0, which is why `all_units` begins there.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 57

> **They ask:** how do i make it so that everything that moves is 20 percent faster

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
        unit.speed *= 1.2

dat.save('changed.dat')
```

Arrows do not become faster with it, so archers hit fast targets less often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 58

> **They ask:** how do i make it so that all units cost 25 percent less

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
            cost.amount = max(1, round(cost.amount * 0.75))

dat.save('changed.dat')
```

The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 59

> **They ask:** Can I use two data mods at once? I want to merge them.

**Vitruvius:** Both replace the same file, so they must become one. This takes the first mod and adds what the second changed. You need three files of **the same version of the game**: the untouched `game.dat`, `first.dat` and `second.dat`.

```python
import copy
from genieutils.datfile import DatFile

game = DatFile.parse('game.dat')        # the untouched file of the game
first = DatFile.parse('first.dat')      # the mod that we keep as it is
second = DatFile.parse('second.dat')    # from here we take what differs from the game

taken, quarrels = 0, []
for g, a, b in zip(game.civs, first.civs, second.civs):
    for number, unit in enumerate(g.units):
        if unit == b.units[number]:
            continue                    # the second mod did not touch it
        if unit == a.units[number]:
            a.units[number] = copy.deepcopy(b.units[number])
            taken += 1
        elif a.units[number] != b.units[number]:
            quarrels.append((g.name, number, unit.name if unit else 'new'))
for name in ('techs', 'effects'):
    for number, (g, a, b) in enumerate(zip(getattr(game, name), getattr(first, name), getattr(second, name))):
        if g == b:
            continue
        if g == a:
            getattr(first, name)[number] = copy.deepcopy(b)
            taken += 1
        elif a != b:
            quarrels.append((name, number, g.name))

grown = any(len(getattr(second, n)) != len(getattr(game, n)) for n in ('techs', 'effects')) or len(second.civs[0].units) != len(game.civs[0].units)
print('taken over:', taken)
print('changed by both, kept as in the first:', quarrels)
if grown:
    print('The second mod has NEW units, technologies or effects. They are not in the result.')
first.save('both.dat')
```

What both have changed, stays as in the first, and the list tells you where. Look at those by hand.

New units and technologies of the second mod are **not** taken over, because both mods give them the same numbers. If both have such things, run the two build scripts one after the other on one file instead, if you have them.

If the mods are by others, ask them before you publish the result. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 60

> **They ask:** Can you write me a mod so that all units cost 50 percent more?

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
            cost.amount = max(1, round(cost.amount * 1.5))

dat.save('changed.dat')
```

The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 61

> **They ask:** Which units in the data file have the most hit points? Top 20.

**Vitruvius:** This only reads, so nothing can break:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

units = [u for u in dat.civs[1].units if u and u.type == 70]
for u in sorted(units, key=lambda u: -u.hit_points)[:20]:
    print(u.hit_points, u.id, u.name)
```

I look at one people only, number 1. The others have the same units, sometimes with other numbers. Heroes and units from the editor are among them.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 62

> **They ask:** I want a mod where all units have 50 percent more hit points.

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
        unit.hit_points = min(32767, max(1, round(unit.hit_points * 1.5)))

dat.save('changed.dat')
```

The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 63

> **They ask:** I changed all units but only one civ got it.
>
> ```python
> for unit in dat.civs[1].units:
>     if unit and unit.type == 70:
>         unit.hit_points *= 2
> ```

**Vitruvius:** Each people has its own copy of every unit, and you changed only people number 1. Go through all:

```python
for civ in dat.civs:
    for unit in civ.units:
        if unit and unit.type == 70:
            unit.hit_points = min(32767, unit.hit_points * 2)
```

Number 0 is Gaia. Keep it in, for wolves and units that wait to be found belong to it.

---

### 64

> **They ask:** my friends always lose in the first 10 minutes, something more forgiving for beginners?

**Vitruvius:** Beginners fail from hunger and from the first raid. So there is more food at the start, and more room inside when danger comes. I call it **Shepherds**:

1. Sheep and other herdables hold 2 times as much food
2. Everyone begins with 500 more food and wood
3. Buildings hold 2 times as many people inside
4. All units have 50 percent more hit points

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

# 1. sheep and other herdables hold 2 times as much food
for unit in all_units():
    if unit.class_ == 58:                       # 58: sheep, turkeys, cows, goats ...
        for store in unit.resource_storages:
            if store.type == 0:
                store.amount *= 2

# 2. everyone begins with 500 more food and wood
for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 500.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 500.0),       # the same for wood
    ]

# 3. buildings hold 2 times as many people inside
for building in all_units(80):
    if building.garrison_capacity:
        building.garrison_capacity = min(250, building.garrison_capacity * 2)

# 4. all units have 50 percent more hit points
for unit in all_units(70):
    if unit.hit_points > 1:
        unit.hit_points = min(32767, max(1, round(unit.hit_points * 1.5)))

import json
from pathlib import Path

place = Path('Shepherds')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Sheep and other herdables hold 2 times as much food; everyone begins with 500 more food and wood; buildings hold 2 times as many people inside; all units have 50 percent more hit points', 'Title': 'Shepherds'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Shepherds` into `mods/local` and switch it on. All players need it.

**Good to know**
- The food lies in a store on the animal itself. Mind that the animals belong to Gaia, people number 0, which is why `all_units` begins there.
- The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.
- More people inside can also mean more arrows outside. Play a siege before you publish it.
- The number is stored in a field that ends at 32767, hence the `min`. Technologies that add hit points still add what they did before.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Nice! One more thing: every tree holds 200 wood.

**Vitruvius:** Add this before `import json`:

```python
# 5. every tree holds 200 wood
for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 200
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Run `build.py` again and add the new rule to the `Description`.

---

### 65

> **They ask:** Mod idea: super aggressive early game, tons of units

**Vitruvius:** Cheap and quick soldiers, and a little more in the store so that the first ones come at once. I call it **Blitz**:

1. All units cost 50 percent less
2. All units take 75 percent less time to train
3. Everyone begins with 200 more food and wood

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

# 1. all units cost 50 percent less
for unit in all_units(70):                      # 70: everything that moves and fights, villagers too
    for cost in unit.creatable.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:      # food, wood, stone, gold. Not the population
            cost.amount = max(1, round(cost.amount * 0.5))

# 2. all units take 75 percent less time to train
for unit in all_units(70):
    for place in unit.creatable.train_locations:
        if place.train_time > 1:
            place.train_time = max(1, round(place.train_time * 0.25))

# 3. everyone begins with 200 more food and wood
for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 200.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 200.0),       # the same for wood
    ]

import json
from pathlib import Path

place = Path('Blitz')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All units cost 50 percent less; all units take 75 percent less time to train; everyone begins with 200 more food and wood', 'Title': 'Blitz'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Blitz` into `mods/local` and switch it on. All players need it.

**Good to know**
- The third cost of a unit is often its place in the population. It must stay 1, and so I only touch the four goods.
- If villagers should grow up as slowly as before, add `and unit.class_ != 4`.
- The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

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

### 66

> **They ask:** Give me the craziest mod you can think of

**Vitruvius:** You asked for it. Each technology can be bought nine times, and everyone runs. I call it **Madness**:

1. Every technology can be researched 9 times
2. Everything that moves is 50 percent faster
3. Everyone begins with 1000 more food and wood

Put `empires2_x2_p1.dat` from the game (`resources/_common/dat`) into an empty folder and this beside it as `build.py`. You need Python and `pip install genieutils-py`.

```python
import copy
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

def all_units(kind=None):
    """Every unit of every people, Gaia too. Each people has its own copy, so each must be changed."""
    for civ in dat.civs:
        for unit in civ.units:
            if unit and kind in (None, unit.type):
                yield unit

# 1. every technology can be researched 9 times
def improves_a_unit(tech):
    return tech.effect_id >= 0 and any(c.type == 3 for c in dat.effects[tech.effect_id].effect_commands)
again = [t for t in dat.techs if t.repeatable and not improves_a_unit(t)]
for tech in again:
    dat.techs += [copy.deepcopy(tech) for _ in range(8)]

# 2. everything that moves is 50 percent faster
for unit in all_units(70):
    if unit.speed:
        unit.speed *= 1.5

# 3. everyone begins with 1000 more food and wood
for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 1000.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 1000.0),       # the same for wood
    ]

import json
from pathlib import Path

place = Path('Madness')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'Every technology can be researched 9 times; everything that moves is 50 percent faster; everyone begins with 1000 more food and wood', 'Title': 'Madness'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Madness` into `mods/local` and switch it on. All players need it.

**Good to know**
- The idea is that of the published "3x Tech Mod", which also leaves out the technologies that turn one unit into another. Those work only once.
- Arrows do not become faster with it, so archers hit fast targets less often.
- The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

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

### 67

> **They ask:** I want to see all the late game stuff without waiting 40 minutes

**Vitruvius:** The quickest road to the Imperial Age is cheap and quick research, for the ages are technologies too. I call it **Renaissance**:

1. All technologies cost 75 percent less
2. All research takes 90 percent less time
3. Villagers work 50 percent more quickly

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

# 1. all technologies cost 75 percent less
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.25))

# 2. all research takes 90 percent less time
for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.1))

# 3. villagers work 50 percent more quickly
for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 1.5

import json
from pathlib import Path

place = Path('Renaissance')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All technologies cost 75 percent less; all research takes 90 percent less time; villagers work 50 percent more quickly', 'Title': 'Renaissance'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Renaissance` into `mods/local` and switch it on. All players need it.

**Good to know**
- The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.
- The ages come faster or slower with it.
- A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Good, but the first point is the wrong measure. Make it so that all technologies cost 50 percent less.

**Vitruvius:** Only the first part changes:

```python
# 1. all technologies cost 50 percent less
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.5))
```

Run `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.

---

### 68

> **They ask:** Can you write me a mod so that villagers work 100 percent more quickly?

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
        unit.bird.work_rate *= 2

dat.save('changed.dat')
```

A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 69

> **They ask:** I want a mod where all buildings cost 50 percent less.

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
            cost.amount = max(1, round(cost.amount * 0.5))

dat.save('changed.dat')
```

Farms and walls are buildings too. If walls should stay dear, leave out the classes 27 and 39 (walls and gates).

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 70

> **They ask:** Data mod: foot archers shoot 2 tiles farther.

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
        unit.type_50.max_range += 2
        unit.type_50.displayed_range += 2

dat.save('changed.dat')
```

They need eyes for it: if the line of sight is smaller than the range, raise `line_of_sight` too.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 71

> **They ask:** Can you write me a mod so that every tree holds 500 wood?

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
            store.amount = 500

dat.save('changed.dat')
```

A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 72

> **They ask:** I want a mod where everyone begins with 1000 more food and wood.

**Vitruvius:** ```python
from genieutils.datfile import DatFile
from genieutils.effect import EffectCommand

dat = DatFile.parse('empires2_x2_p1.dat')

for civ in dat.civs[1:]:                        # not Gaia
    dat.effects[civ.tech_tree_id].effect_commands += [
        EffectCommand(1, 0, 1, -1, 1000.0),       # 1: change goods; 0: food; 1: add
        EffectCommand(1, 1, 1, -1, 1000.0),       # the same for wood
    ]

dat.save('changed.dat')
```

The game's own list has hidden bonuses such as "+50f +50w", so goods can be given in this way. Do it once for each `tech_tree_id`: if two civilizations shared one, they would get it twice.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 73

> **They ask:** I want a mod where villagers work 200 percent more quickly.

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
        unit.bird.work_rate *= 3

dat.save('changed.dat')
```

A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 74

> **They ask:** I want a slow, epic game like when I was a kid, 3 hours long

**Vitruvius:** Slowness has to come from the economy, not from weak soldiers. The woods hold more, so that they last through the long evening. I call it **Old School**:

1. All technologies cost 100 percent more
2. All research takes 100 percent more time
3. Villagers work 25 percent more slowly
4. Every tree holds 300 wood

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

# 1. all technologies cost 100 percent more
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 2))

# 2. all research takes 100 percent more time
for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 2))

# 3. villagers work 25 percent more slowly
for unit in all_units(70):
    if unit.class_ == 4:                        # 4: civilians. Each trade is a unit of its own: farmer, woodcutter ...
        unit.bird.work_rate *= 0.75

# 4. every tree holds 300 wood
for unit in all_units():
    for store in unit.resource_storages:
        if store.type == 1 and store.amount > 50:        # 1: wood
            store.amount = 300

import json
from pathlib import Path

place = Path('Old School')
(place / 'resources/_common/dat').mkdir(parents=True, exist_ok=True)
(place / 'info.json').write_text(json.dumps({'Author': 'You', 'CacheStatus': 0, 'Description': 'All technologies cost 100 percent more; all research takes 100 percent more time; villagers work 25 percent more slowly; every tree holds 300 wood', 'Title': 'Old School'}, indent=4), encoding='utf-8')
dat.save(str(place / 'resources/_common/dat/empires2_x2_p1.dat'))
print('Done:', place)
```

Move the folder `Old School` into `mods/local` and switch it on. All players need it.

**Good to know**
- The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.
- The ages come faster or slower with it.
- A villager becomes another unit whenever he changes his trade. That is why one changes the whole class and not only number 83. They carry as much as before, so they also walk more often.
- A published mod, "Community Games", finds the trees in the same way: everything that holds more than 50 wood.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

*Vitruvio Factum.*

> **They ask:** Good, but the first point is the wrong measure. Make it so that all technologies cost 50 percent less.

**Vitruvius:** Only the first part changes:

```python
# 1. all technologies cost 50 percent less
for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.5))
```

Run `build.py` again. It begins each time with the untouched file, so the old measure does not remain underneath. Change the line in `Description` too, for that is what the others read.

---

### 75

> **They ask:** Can you write me a mod so that all research takes 50 percent less time?

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.5))

dat.save('changed.dat')
```

The ages come faster or slower with it.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 76

> **They ask:** Data mod: all research takes 90 percent less time.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for place in tech.research_locations:
        if place.research_time > 1:
            place.research_time = max(1, round(place.research_time * 0.1))

dat.save('changed.dat')
```

The ages come faster or slower with it.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 77

> **They ask:** I want a mod where all technologies cost 50 percent less.

**Vitruvius:** ```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')

for tech in dat.techs:
    for cost in tech.resource_costs:
        if 0 <= cost.type <= 3 and cost.amount > 0:
            cost.amount = max(1, round(cost.amount * 0.5))

dat.save('changed.dat')
```

The ages are technologies as well, so the way up changes its price too. To spare them, skip the numbers 101, 102 and 103.

Save the result as `resources/_common/dat/empires2_x2_p1.dat` in a mod folder of your own. All players need the mod. I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

[Back to the list](README.md)
