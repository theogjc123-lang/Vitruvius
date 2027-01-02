# New buildings and arrows: data mods, page 1 of 1

### 1

> **They ask:** I want to make a new building

**Vitruvius:** Gladly. Three questions: **for which civilization**, **which building should it resemble**, and **what is it good for**: training, shelter, shooting, or trade?

If you leave it to me, tell me only the civilization, and I will propose something that fits it.

---

### 2

> **They ask:** I want a new building for the Vikings: a bigger, sturdier house people can hide in.

**Vitruvius:** The **Longhouse**, a house with strong walls and room for ten. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the House and change:
- price 25 wood → 60 wood
- hit points 550 → 900
- time to build 25 → 35 seconds
- room for 10 people inside: villagers, infantry, riders and monks
- only the Vikings can build it, from the Dark Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 3,164 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the House, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the House itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 3

> **They ask:** I want the archers of the Saracens to hit moving targets without Ballistics.

**Vitruvius:** Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]

dat.save('changed.dat')
```

Why a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.

One consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 4

> **They ask:** The archers of the Japanese should hurt everyone standing close to the target too.

**Vitruvius:** That is the property of mangonels, in small:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[484].civ          # Yasama belongs to the Japanese
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy

dat.save('changed.dat')
```

Half a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.

Try it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 5

> **They ask:** I want a new building for the Teutons: a monastery that also trains knights.

**Vitruvius:** The **Commandery**, a monastery of fighting brothers. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Monastery and change:
- price 175 wood → 175 wood, 75 stone
- hit points 2100 → 2400
- time to build 40 → 60 seconds
- room for 10 people inside: villagers, infantry, riders and monks
- it trains: Teutonic Knight, Elite Teutonic Knight; Monk. Their old building keeps them too, and they still need what they needed before
- only the Teutons can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,285 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Monastery, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Monastery itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Better from the Imperial Age on.

**Vitruvius:** One number in part 3:

```python
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
```

The ages are technologies: 101 is the Feudal Age, 102 the Castle Age and 103 the Imperial Age. Our hidden technology waits for that one. Run the script again on the untouched file.

---

### 6

> **They ask:** I want the Longbowman of the Britons to shoot fire arrows from the start.

**Vitruvius:** Good news: the burning arrows are already in the game. One only has to point to them.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[3].civ            # Yeomen belongs to the Britons
civ = dat.civs[owner]
SHOOTERS = (8, 530)                 # Longbowman, Elite Longbowman

# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning

dat.save('changed.dat')
```

This is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).

I know the burning arrows by their names in a list of the game's units. If the script prints that there is none, send me the name it shows.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 7

> **They ask:** data mod, Britons, a cheaper archery range

**Vitruvius:** The **Archery Butts**, an open field for practice, cheap and frail. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Archery Range and change:
- price 175 wood → 110 wood
- hit points 1500 → 900
- time to build 50 → 30 seconds
- it trains: Archer, Crossbowman, Arbalester. Their old building keeps them too, and they still need what they needed before
- only the Britons can build it, from the Feudal Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,171 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Archery Range, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Archery Range itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it also train Scout Cavalry, Light Cavalry, Hussar?

**Vitruvius:** Extend the list:

```python
TRAINS = [(4, 24, 492), (448, 546, 441)]
```

Each bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.

The Britons train them here only if they have them at all. This opens a second door, but it gives no new unit.

---

### 8

> **They ask:** I want the Cavalry Archers of the Turks to shoot fire arrows from the start.

**Vitruvius:** Good news: the burning arrows are already in the game. One only has to point to them.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[491].civ          # Sipahi belongs to the Turks
civ = dat.civs[owner]
SHOOTERS = (39, 474)                # Cavalry Archer, Heavy Cavalry Archer

# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning

dat.save('changed.dat')
```

This is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).

I know the burning arrows by their names in a list of the game's units. If the script prints that there is none, send me the name it shows.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 9

> **They ask:** I want the archers of the Ethiopians to hit moving targets without Ballistics.

**Vitruvius:** Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[574].civ          # Royal Heirs belongs to the Ethiopians
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]

dat.save('changed.dat')
```

Why a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.

One consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 10

> **They ask:** The archers of the Saracens should hurt everyone standing close to the target too.

**Vitruvius:** That is the property of mangonels, in small:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[28].civ           # Bimaristan belongs to the Saracens
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy

dat.save('changed.dat')
```

Half a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.

Try it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 11

> **They ask:** How do I make the Chu Ko Nu of the Chinese shoot 3 arrows at once?

**Vitruvius:** The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[462].civ          # Great Wall belongs to the Chinese
civ = dat.civs[owner]
SHOOTERS = (73, 559)                # Chu Ko Nu, Elite Chu Ko Nu

for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are

dat.save('changed.dat')
```

**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.

Three arrows at once make a very strong unit. Raise the price, or begin with 2.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 12

> **They ask:** I want the Mangudai of the Mongols to hit moving targets without Ballistics.

**Vitruvius:** Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[487].civ          # Nomads belongs to the Mongols
civ = dat.civs[owner]
SHOOTERS = (11, 561)                # Mangudai, Elite Mangudai

new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]

dat.save('changed.dat')
```

Why a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.

One consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 13

> **They ask:** My new market trains camels, but now the stable cannot any more!
>
> ```python
> place = unit.creatable.train_locations[0]
> place.unit_id = new_id
> ```

**Vitruvius:** You have moved the one place they had. A unit has a **list** of places, so add a second one:

```python
extra = copy.deepcopy(unit.creatable.train_locations[0])
extra.unit_id, extra.button_id = new_id, 1
unit.creatable.train_locations.append(extra)
```

The copy is important. Without it both entries would be one and the same thing.

---

### 14

> **They ask:** How do I make the Cavalry Archers of the Huns shoot 3 arrows at once?

**Vitruvius:** The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[483].civ          # Marauders belongs to the Huns
civ = dat.civs[owner]
SHOOTERS = (39, 474)                # Cavalry Archer, Heavy Cavalry Archer

for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are

dat.save('changed.dat')
```

**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.

Three arrows at once make a very strong unit. Raise the price, or begin with 2.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 15

> **They ask:** What is the difference between total_projectiles and max_total_projectiles?

**Vitruvius:** `total_projectiles` is how many arrows fly at each shot when nobody is inside. `max_total_projectiles` is the most that can fly when people are inside and help.

A Castle fires 5 by itself and more with a garrison. If you raise only the first above the second, you leave it to the game to decide which one counts, so raise both.

---

### 16

> **They ask:** data mod, Byzantines, a late building that trains cataphracts

**Vitruvius:** The **Hippodrome**, a race course where Cataphracts are trained. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Stable and change:
- price 175 wood → 250 wood, 150 gold
- hit points 1500 → 3000
- time to build 50 → 90 seconds
- room for 10 people inside: villagers, infantry, riders and monks
- it trains: Cataphract, Elite Cataphract. Their old building keeps them too, and they still need what they needed before
- only the Byzantines can build it, from the Imperial Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,275 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Stable, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Stable itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it also train Archer, Crossbowman, Arbalester?

**Vitruvius:** Extend the list:

```python
TRAINS = [(40, 553), (4, 24, 492)]
```

Each bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.

The Byzantines train them here only if they have them at all. This opens a second door, but it gives no new unit.

---

### 17

> **They ask:** I want the skirmishers of the Byzantines to hit moving targets without Ballistics.

**Vitruvius:** Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[464].civ          # Greek Fire belongs to the Byzantines
civ = dat.civs[owner]
SHOOTERS = (7, 6, 1155)             # Skirmisher, Elite Skirmisher, Imperial Skirmisher

new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]

dat.save('changed.dat')
```

Why a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.

One consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 18

> **They ask:** Can my new building have its own 3D look?

**Vitruvius:** Not by the data file alone. It can only point to pictures that are in the game. But there are many that one seldom sees, such as the Yurts (712 to 715), the Pavilions (624 to 626) or the Mosque (655) of the editor.

Take over `standing_graphic` from one of them. Then take its size on the ground as well (`collision_size_x`, `collision_size_y`, `clearance_size`), or people will walk through its walls. I have not tried this in the game.

---

### 19

> **They ask:** I want the archers of the Japanese to hit moving targets without Ballistics.

**Vitruvius:** Ballistics only sets a sign on the arrows. I set it from the beginning, on an arrow of their own:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[484].civ          # Yasama belongs to the Japanese
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

new = {}                                       # old arrow -> our own copy of it
for number in SHOOTERS:
    unit = civ.units[number]
    old = unit.type_50.projectile_unit_id
    if old not in new:
        new[old] = len(civ.units)
        for people in dat.civs:                # the lists must stay equally long
            arrow = copy.deepcopy(people.units[old])
            people.units.append(arrow)
            if arrow:
                arrow.id = arrow.copy_id = arrow.base_id = new[old]
                arrow.projectile.smart_mode |= 1          # 1: aim where the target will be
    unit.type_50.projectile_unit_id = new[old]

dat.save('changed.dat')
```

Why a copy? Several units may use the same arrow. If I changed the old one, others of this people would learn to aim as well.

One consequence: technologies that name the old arrow no longer reach the new one. For Ballistics that does not matter, for they already have it.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 20

> **They ask:** In my Camel Market the camel button disappears after I research Heavy Camel Rider.
>
> ```python
> TRAINS = [(329,)]
> ```

**Vitruvius:** After the upgrade your people train another unit, number 330, and that one does not know the new building. Name the whole line:

```python
TRAINS = [(329, 330, 207)]        # Camel Rider, Heavy Camel Rider, Imperial Camel Rider
```

All three get the same button. Only one of them is ever to be seen.

---

### 21

> **They ask:** I want a new building for the Celts: a cheaper tower with more room inside.

**Vitruvius:** The **Broch**, a round stone tower with room for ten. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Watch Tower and change:
- price 125 stone, 35 wood → 50 wood, 90 stone
- hit points 850 → 1100
- time to build 80 → 60 seconds
- room for 10 people inside: villagers, infantry, riders and monks
- only the Celts can build it, from the Feudal Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 3,832 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Watch Tower, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Watch Tower itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Better from the Castle Age on.

**Vitruvius:** One number in part 3:

```python
tech.required_techs, tech.required_tech_count = (102, -1, -1, -1, -1, -1), 1       # Castle Age
```

The ages are technologies: 101 is the Feudal Age, 102 the Castle Age and 103 the Imperial Age. Our hidden technology waits for that one. Run the script again on the untouched file.

---

### 22

> **They ask:** My new building can be built by every civ and already in the Dark Age.
>
> ```python
> for people in dat.civs:
>     unit = copy.deepcopy(people.units[BASE])
>     unit.enabled = 1
>     people.units.append(unit)
> ```

**Vitruvius:** `enabled = 1` means: there from the first minute, and you wrote it for all. Set it to 0 for everyone and let a hidden technology of your one people allow it when the age comes:

```python
unit.enabled = 0

# later, once:
dat.effects.append(Effect('Camel Market (make avail)', [EffectCommand(2, new_id, 1, -1, 0.0)]))
```

Type 2 with a 1 behind it means "make this unit available". The technology with this effect needs your civilization in `tech.civ` and the age in `tech.required_techs`.

---

### 23

> **They ask:** How do I make the archers of the Mayans shoot 3 arrows at once?

**Vitruvius:** The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[485].civ          # Hul'che Javelineers belongs to the Mayans
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are

dat.save('changed.dat')
```

**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.

Three arrows at once make a very strong unit. Raise the price, or begin with 2.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 24

> **They ask:** How do I make a building "Caravan Post" for the Malians? It should be a small cheap market that makes trade carts.

**Vitruvius:** The **Caravan Post**, a small market for the long road. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Market and change:
- price 175 wood → 120 wood
- hit points 1800 → 1200
- time to build 60 → 40 seconds
- room for 5 people inside: villagers, infantry, riders and monks
- it trains: Trade Cart (Empty), Trade Cart (Full). Their old building keeps them too, and they still need what they needed before
- only the Malians can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,268 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Market, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Market itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 25

> **They ask:** I want a new building for the Saracens: a market that also trains camels.

**Vitruvius:** The **Camel Market**, a market where one buys the riders along with the animals. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Market and change:
- price 175 wood → 200 wood, 50 gold
- hit points 1800 → 1800
- time to build 60 → 60 seconds
- it trains: Camel Rider, Heavy Camel Rider, Imperial Camel Rider. Their old building keeps them too, and they still need what they needed before
- only the Saracens can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,194 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Market, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Market itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Better from the Imperial Age on.

**Vitruvius:** One number in part 3:

```python
tech.required_techs, tech.required_tech_count = (103, -1, -1, -1, -1, -1), 1       # Imperial Age
```

The ages are technologies: 101 is the Feudal Age, 102 the Castle Age and 103 the Imperial Age. Our hidden technology waits for that one. Run the script again on the untouched file.

---

### 26

> **They ask:** data mod, Franks, a cheap second stable just for knights

**Vitruvius:** The **Tournament Ground**, a second school for knights, small and quickly built. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Stable and change:
- price 175 wood → 150 wood, 75 gold
- hit points 1500 → 1500
- time to build 50 → 45 seconds
- room for 5 people inside: villagers, infantry, riders and monks
- it trains: Knight, Cavalier, Paladin. Their old building keeps them too, and they still need what they needed before
- only the Franks can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,350 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Stable, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Stable itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it also train Archer, Crossbowman, Arbalester?

**Vitruvius:** Extend the list:

```python
TRAINS = [(38, 283, 569), (4, 24, 492)]
```

Each bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.

The Franks train them here only if they have them at all. This opens a second door, but it gives no new unit.

---

### 27

> **They ask:** How do I make a building "Elephant Yard" for the Persians? It should be a yard for war elephants outside the castle.

**Vitruvius:** The **Elephant Yard**, a strong yard for War Elephants. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Stable and change:
- price 175 wood → 300 wood, 100 stone
- hit points 1500 → 2800
- time to build 50 → 80 seconds
- it trains: War Elephant, Elite War Elephant. Their old building keeps them too, and they still need what they needed before
- only the Persians can build it, from the Imperial Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,161 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Stable, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Stable itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 28

> **They ask:** Why do you set `unit.building.tech_id = -1` on a new building?

**Vitruvius:** A finished building can set off a hidden technology. That is how the game notices that you now have such a building, and other things may wait for it. A copy inherits this, so your new one would count as the old one.

With -1 it sets off nothing. If you **want** it to count as the old one, for example a second kind of Barracks that opens the same doors, leave the line out.

---

### 29

> **They ask:** How do I make a building "Hill Fort" for the Ethiopians? It should be a smaller, cheaper castle.

**Vitruvius:** The **Hill Fort**, a smaller castle for two thirds of the stone. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Castle and change:
- price 650 stone → 450 stone
- hit points 4800 → 3200
- time to build 200 → 130 seconds
- room for 15 people inside: villagers, infantry, riders and monks
- only the Ethiopians can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 3,871 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Castle, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Castle itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 30

> **They ask:** The skirmishers of the Byzantines should hurt everyone standing close to the target too.

**Vitruvius:** That is the property of mangonels, in small:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[464].civ          # Greek Fire belongs to the Byzantines
civ = dat.civs[owner]
SHOOTERS = (7, 6, 1155)             # Skirmisher, Elite Skirmisher, Imperial Skirmisher

for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy

dat.save('changed.dat')
```

Half a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.

Try it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 31

> **They ask:** The Mangudai of the Mongols should hurt everyone standing close to the target too.

**Vitruvius:** That is the property of mangonels, in small:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[487].civ          # Nomads belongs to the Mongols
civ = dat.civs[owner]
SHOOTERS = (11, 561)                # Mangudai, Elite Mangudai

for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy

dat.save('changed.dat')
```

Half a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.

Try it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 32

> **They ask:** How does a villager get a new building into his menu?

**Vitruvius:** In the data file the villager "trains" buildings. The place of training of a House is not a building but the villager at work, number 118. The button is a number like everywhere: 1 to 15 is the first page, 21 to 35 the second.

So a new building needs 118 as its place, and a button that no other building uses on that page.

---

### 33

> **They ask:** How do I make the Cavalry Archers of the Turks shoot 3 arrows at once?

**Vitruvius:** The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[491].civ          # Sipahi belongs to the Turks
civ = dat.civs[owner]
SHOOTERS = (39, 474)                # Cavalry Archer, Heavy Cavalry Archer

for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are

dat.save('changed.dat')
```

**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.

Three arrows at once make a very strong unit. Raise the price, or begin with 2.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 34

> **They ask:** The archers of the Ethiopians should hurt everyone standing close to the target too.

**Vitruvius:** That is the property of mangonels, in small:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[574].civ          # Royal Heirs belongs to the Ethiopians
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

for number in SHOOTERS:
    unit = civ.units[number]
    unit.type_50.blast_width = 0.5             # in tiles around the target
    unit.type_50.blast_attack_level = 2 + 4    # 2: units nearby, 4: only those of the enemy

dat.save('changed.dat')
```

Half a tile is enough for units that stand shoulder to shoulder. The level is a sum of signs: 2 for units nearby, and 4 so that only enemies are hurt. Without the 4 they would hit their own men.

Try it against a dense crowd before you publish it. Such archers can wipe out an army of infantry.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 35

> **They ask:** I want the archers of the Mayans to shoot fire arrows from the start.

**Vitruvius:** Good news: the burning arrows are already in the game. One only has to point to them.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[485].civ          # Hul'che Javelineers belongs to the Mayans
civ = dat.civs[owner]
SHOOTERS = (4, 24, 492)             # Archer, Crossbowman, Arbalester

# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning

dat.save('changed.dat')
```

This is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).

I know the burning arrows by their names in a list of the game's units. If the script prints that there is none, send me the name it shows.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 36

> **They ask:** Which building should I copy for my new one?

**Vitruvius:** The one that **does** most nearly the same, and that stands on the same kind of ground.

- to train soldiers: Barracks, Stable or Archery Range
- to shoot: Watch Tower, or Castle if it shall fire many arrows
- only shelter: House
- to trade: Market

Keep away from Town Centers, gates and farms. A Town Center consists of several parts, a gate has one form for each direction, and a farm is ground that is used up. I would not begin with those.

---

### 37

> **They ask:** How do I make a building "Castra" for the Romans? It should be a fortified barracks where troops can garrison.

**Vitruvius:** The **Castra**, the camp of a legion, with room for fifteen men. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Barracks and change:
- price 175 wood → 150 wood, 50 stone
- hit points 1200 → 2000
- time to build 50 → 60 seconds
- room for 15 people inside: villagers, infantry, riders and monks
- it trains: Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion; Spearman, Pikeman, Halberdier. Their old building keeps them too, and they still need what they needed before
- only the Romans can build it, from the Feudal Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,327 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Barracks, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Barracks itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 38

> **They ask:** data mod, Japanese, a dojo that trains samurai

**Vitruvius:** The **Dojo**, a school of the sword. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Barracks and change:
- price 175 wood → 175 wood, 50 gold
- hit points 1200 → 1500
- time to build 50 → 50 seconds
- room for 5 people inside: villagers, infantry, riders and monks
- it trains: Samurai, Elite Samurai. Their old building keeps them too, and they still need what they needed before
- only the Japanese can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,173 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Barracks, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Barracks itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it also train Archer, Crossbowman, Arbalester?

**Vitruvius:** Extend the list:

```python
TRAINS = [(291, 560), (4, 24, 492)]
```

Each bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.

The Japanese train them here only if they have them at all. This opens a second door, but it gives no new unit.

---

### 39

> **They ask:** I copied a House and gave it `garrison_capacity = 10`, but nobody can go inside.

**Vitruvius:** The number of places is one thing, who may enter is another. A House lets nobody in. Set the second field too:

```python
unit.garrison_capacity = 10
unit.building.garrison_type = 1 + 2 + 4 + 8
```

It is a sum of signs: 1 villagers, 2 infantry, 4 riders, 8 monks, 16 herdables, 32 siege, 64 ships. Add those you want to let in.

The unit must also know how to enter a building at all. Common soldiers and villagers do.

---

### 40

> **They ask:** How do I make the Longbowman of the Britons shoot 3 arrows at once?

**Vitruvius:** The Chu Ko Nu show the way. They have two numbers for it, and one field for what the further arrows are:

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[3].civ            # Yeomen belongs to the Britons
civ = dat.civs[owner]
SHOOTERS = (8, 530)                 # Longbowman, Elite Longbowman

for number in SHOOTERS:
    unit = civ.units[number]
    unit.creatable.total_projectiles = 3.0
    unit.creatable.max_total_projectiles = 3
    unit.creatable.secondary_projectile_unit = unit.type_50.projectile_unit_id      # what the second and third arrow are

dat.save('changed.dat')
```

**Mind the further arrows.** The first does the damage of the archer. For the others, Advanced Genie Editor notes that the secondary projectile uses its own attack values. So look at the attack of that arrow in the editor: if it has none, the extra arrows will hardly hurt.

Three arrows at once make a very strong unit. Raise the price, or begin with 2.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 41

> **They ask:** I want the Chu Ko Nu of the Chinese to shoot fire arrows from the start.

**Vitruvius:** Good news: the burning arrows are already in the game. One only has to point to them.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[462].civ          # Great Wall belongs to the Chinese
civ = dat.civs[owner]
SHOOTERS = (73, 559)                # Chu Ko Nu, Elite Chu Ko Nu

# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning

dat.save('changed.dat')
```

This is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).

I know the burning arrows by their names in a list of the game's units. If the script prints that there is none, send me the name it shows.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 42

> **They ask:** data mod, Chinese, a workshop that makes only scorpions

**Vitruvius:** The **Ballista Yard**, a workshop for scorpions alone. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Siege Workshop and change:
- price 200 wood → 150 wood, 50 gold
- hit points 1500 → 1400
- time to build 40 → 45 seconds
- it trains: Scorpion, Heavy Scorpion. Their old building keeps them too, and they still need what they needed before
- only the Chinese can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,167 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Siege Workshop, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Siege Workshop itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Can it also train Archer, Crossbowman, Arbalester?

**Vitruvius:** Extend the list:

```python
TRAINS = [(279, 542), (4, 24, 492)]
```

Each bracket is one line of units and gets one button. All stages of a line must stand in it, or the button vanishes after the first upgrade.

The Chinese train them here only if they have them at all. This opens a second door, but it gives no new unit.

---

### 43

> **They ask:** I want the Cavalry Archers of the Huns to shoot fire arrows from the start.

**Vitruvius:** Good news: the burning arrows are already in the game. One only has to point to them.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
owner = dat.techs[483].civ          # Marauders belongs to the Huns
civ = dat.civs[owner]
SHOOTERS = (39, 474)                # Cavalry Archer, Heavy Cavalry Archer

# every arrow is a unit of its own. The game has a burning sister for many of them, called "... (Fire)"
by_name = {u.name: u.id for u in civ.units if u}
for number in SHOOTERS:
    unit = civ.units[number]
    arrow = civ.units[unit.type_50.projectile_unit_id]
    burning = by_name.get(arrow.name + ' (Fire)')
    if burning is None:
        print('no burning arrow for', unit.name, '-', arrow.name)
    else:
        unit.type_50.projectile_unit_id = burning

dat.save('changed.dat')
```

This is for the eye. The damage is a number of the archer and stays as it was. If the fire shall also burn, raise his attack against buildings (class 11).

I know the burning arrows by their names in a list of the game's units. If the script prints that there is none, send me the name it shows.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 44

> **They ask:** Can a new building also research technologies?

**Vitruvius:** Yes. A technology has a list of places, just as a unit has. Add one:

```python
place = copy.deepcopy(dat.techs[22].research_locations[0])      # 22: Loom
place.location_id, place.button_id = new_id, 6
dat.techs[22].research_locations.append(place)
```

A technology is the same for all peoples, but those who do not have the building never see the button. Take a button that no unit uses there.

---

### 45

> **They ask:** How do I make a building "Mead Hall" for the Goths? It should be a hall that trains huskarls so i dont need castles.

**Vitruvius:** The **Mead Hall**, a hall where Huskarls are trained without a Castle. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Barracks and change:
- price 175 wood → 200 wood
- hit points 1200 → 1600
- time to build 50 → 50 seconds
- room for 20 people inside: villagers, infantry, riders and monks
- it trains: Huskarl, Elite Huskarl. Their old building keeps them too, and they still need what they needed before
- only the Goths can build it, from the Castle Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,242 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Barracks, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Barracks itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

---

### 46

> **They ask:** I want a new building for the Mongols: a cheap, weak stable that is built very fast.

**Vitruvius:** The **Horse Camp**, a light camp that stands in twenty seconds. A new building is made like a new unit: one copies the nearest relative. The only difference is who "trains" it, namely the villager.

I copy the Stable and change:
- price 175 wood → 100 wood
- hit points 1500 → 700
- time to build 50 → 20 seconds
- it trains: Scout Cavalry, Light Cavalry, Hussar. Their old building keeps them too, and they still need what they needed before
- only the Mongols can build it, from the Feudal Age on

Put `empires2_x2_p1.dat` and `key-value-strings-utf8.txt` from the game beside the script.

> *[File of 4,125 characters, whole in the lesson itself.]*

You get two folders for `mods/local`, one with the data and one with the texts. Switch both on.

**Good to know**
- It looks like the Stable, and it does not change its look with the ages, because those changes name the old building and not the new one.
- No technology knows it yet. What makes buildings in general stronger works by class and reaches it too. What names the Stable itself does not.
- The computer player will not build it, for no script names it.
- If `free buttons` is empty, the page of the villager is full. Then give up a building you do not need and take its button.

I have run this on a small stand-in for the data file, not on yours, and not in the game.

> **They ask:** Better from the Castle Age on.

**Vitruvius:** One number in part 3:

```python
tech.required_techs, tech.required_tech_count = (102, -1, -1, -1, -1, -1), 1       # Castle Age
```

The ages are technologies: 101 is the Feudal Age, 102 the Castle Age and 103 the Imperial Age. Our hidden technology waits for that one. Run the script again on the untouched file.

---

[Back to the list](README.md)
