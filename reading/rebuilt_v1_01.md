# Whole civilizations rebuilt from one wish, page 1 of 2

### 1

> **They ask:** redesign the Mongols for me

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Night Guard**, Castle | a Mangudai with more HP but less speed |
| Technology | **The Great Hunt**, Castle, Imperial Age | Mangudai, Elite Mangudai +2 line of sight, +2 attack against siege units; the Night Guard gains too |
| Bonus | for the Mongols alone | scouts cost 10 percent less |
| In return | | no Hoardings any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,314 characters, whole in the lesson itself.]*

**What comes out**

```text
Mongols Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Mongols Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Mangudai, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 2

> **They ask:** I want a complete data mod for the Slavs: a new unit "Hearth Companion" (a Boyar with more pierce armour), a technology "Druzhina Oath" (Boyars with 20 more HP), and the bonus that Boyars cost 10 percent less. They should lose Siege Engineers for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Hearth Companion**, Castle | a Boyar with more pierce armour |
| Technology | **Druzhina Oath**, Castle, Imperial Age | Boyar, Elite Boyar +20 hit points; the Hearth Companion gains too |
| Bonus | for the Slavs alone | Boyars cost 10 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,013 characters, whole in the lesson itself.]*

**What comes out**

```text
Slavs Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Slavs Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Boyar, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Hearth Companion is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {FOOD: 80, GOLD: 100}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 3

> **They ask:** I want a complete data mod for the Italians: a new unit "Bridge Guard" (a crossbowman with armour), a technology "Banco di San Giorgio" (faster Trade Carts that survive longer), and the bonus that Trade Carts are 10 percent faster. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Bridge Guard**, Castle | a crossbowman with armour |
| Technology | **Banco di San Giorgio**, Market, Castle Age | Trade Cart (Empty), Trade Cart (Full) speed +10 percent, +50 hit points |
| Bonus | for the Italians alone | Trade Carts are 10 percent faster |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,208 characters, whole in the lesson itself.]*

**What comes out**

```text
Italians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Italians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Crossbowman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 4

> **They ask:** I want a complete data mod for the Magyars: a new unit "Black Rider" (a Magyar Huszar with more armour), a technology "Parthian Shot" (faster Cavalry Archers, and Magyar Huszars that see farther), and the bonus that scouts do 1 more melee damage in the Feudal Age and 2 in the Castle Age. They should lose Heated Shot for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Black Rider**, Castle | a Magyar Huszar with more armour |
| Technology | **Parthian Shot**, Castle, Imperial Age | Magyar Huszar, Elite Magyar Huszar +2 line of sight; Cavalry Archer, Heavy Cavalry Archer speed +5 percent; the Black Rider gains too |
| Bonus | for the Magyars alone | scouts do 1 more melee damage in the Feudal Age and 2 in the Castle Age |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,337 characters, whole in the lesson itself.]*

**What comes out**

```text
Magyars Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Magyars Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Magyar Huszar, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Magyars Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Magyars Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

### 5

> **They ask:** Build me a data mod that gives the Britons a new identity.

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Forester**, Castle | a crossbowman with longer range but fewer HP |
| Technology | **Village Butts**, Castle, Imperial Age | Longbowman, Elite Longbowman time between two attacks -10 percent |
| Bonus | for the Britons alone | archers cost 10 percent less |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,164 characters, whole in the lesson itself.]*

**What comes out**

```text
Britons Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Britons Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Crossbowman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 6

> **They ask:** I want a complete data mod for the Chinese: a new unit "Heavy Repeater" (a faster shooting but weaker scorpion), a technology "Repeating Mechanism" (Chu Ko Nu with a shorter pause between volleys), and the bonus that scorpions cost 15 percent less. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Heavy Repeater**, Siege Workshop | a faster shooting but weaker scorpion |
| Technology | **Repeating Mechanism**, Castle, Imperial Age | Chu Ko Nu, Elite Chu Ko Nu time between two attacks -15 percent |
| Bonus | for the Chinese alone | scorpions cost 15 percent less |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,167 characters, whole in the lesson itself.]*

**What comes out**

```text
Chinese Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Chinese Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Scorpion, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 7

> **They ask:** Make the Franks interesting again. A whole mod please.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Gendarme**, Castle | a heavy knight from the Castle |
| Technology | **Oath of the Peers**, Stable, Imperial Age | Knight, Cavalier, Paladin +10 hit points; the Gendarme gains too |
| Bonus | for the Franks alone | Throwing Axemen have 5 more hit points from the Imperial Age on |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,771 characters, whole in the lesson itself.]*

**What comes out**

```text
Franks Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Franks Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Knight, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 8

> **They ask:** I want a mod called Vikings Reborn. You decide what is in it.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Wolfskin**, Castle | a Berserk with much attack and no armour |
| Technology | **Skjaldborg**, Barracks, Castle Age | Berserk, Elite Berserk +1 pierce armour; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion +1 pierce armour; the Wolfskin gains too |
| Bonus | for the Vikings alone | Berserks do 2 more damage to buildings |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,618 characters, whole in the lesson itself.]*

**What comes out**

```text
Vikings Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Vikings Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Berserk, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 9

> **They ask:** I want a complete data mod for the Goths: a new unit "Oathsworn" (a stronger Huskarl, but slower to train), a technology "Spoils of Rome" (infantry that tears down buildings), and the bonus that Huskarls are 5 percent faster. They should lose Ring Archer Armor for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Oathsworn**, Castle | a stronger Huskarl, but slower to train |
| Technology | **Spoils of Rome**, Barracks, Imperial Age | Huskarl, Elite Huskarl +4 attack against buildings; Militia, Man-at-Arms, Long Swordsman, Two-Handed Swordsman, Champion +2 attack against buildings; the Oathsworn gains too |
| Bonus | for the Goths alone | Huskarls are 5 percent faster |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,558 characters, whole in the lesson itself.]*

**What comes out**

```text
Goths Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Goths Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Huskarl, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Oathsworn is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {FOOD: 95, GOLD: 55}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 10

> **They ask:** I want a complete data mod for the Huns: a new unit "Ring Rider" (a light rider who hurts villagers and archers), a technology "Scourge" (Tarkans that burn buildings faster), and the bonus that Cavalry Archers see 2 tiles farther. They should lose Arson for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Ring Rider**, Stable | a light rider who hurts villagers and archers |
| Technology | **Scourge**, Castle, Imperial Age | Tarkan, Elite Tarkan +5 attack against buildings, speed +5 percent |
| Bonus | for the Huns alone | Cavalry Archers see 2 tiles farther |
| In return | | no Arson any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 5,979 characters, whole in the lesson itself.]*

**What comes out**

```text
Huns Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Huns Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Scout Cavalry, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Arson after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 602.0))
```

In part 5 also remove the piece at the end that says `No Arson`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 11

> **They ask:** I want a mod called Magyars Reborn. You decide what is in it.

**Vitruvius:** Gladly. Whoever receives three gifts must give something back, so I also take one thing away.

| | | |
|---|---|---|
| Unit | **Black Rider**, Castle | a Magyar Huszar with more armour |
| Technology | **Parthian Shot**, Castle, Imperial Age | Magyar Huszar, Elite Magyar Huszar +2 line of sight; Cavalry Archer, Heavy Cavalry Archer speed +5 percent; the Black Rider gains too |
| Bonus | for the Magyars alone | scouts do 1 more melee damage in the Feudal Age and 2 in the Castle Age |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,337 characters, whole in the lesson itself.]*

**What comes out**

```text
Magyars Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Magyars Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Magyar Huszar, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 12

> **They ask:** I want a complete data mod for the Turks: a new unit "Solak" (a Janissary with armour), a technology "Corps of the Hearth" (Janissaries with one more range), and the bonus that Janissaries have 1 more melee armour in the Castle Age and 2 in the Imperial Age. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Solak**, Castle | a Janissary with armour |
| Technology | **Corps of the Hearth**, Castle, Imperial Age | Janissary, Elite Janissary +1 range; the Solak gains too |
| Bonus | for the Turks alone | Janissaries have 1 more melee armour in the Castle Age and 2 in the Imperial Age |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,883 characters, whole in the lesson itself.]*

**What comes out**

```text
Turks Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Turks Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Janissary, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Architecture after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 51.0))
```

In part 5 also remove the piece at the end that says `No Architecture`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 13

> **They ask:** Build me a data mod that gives the Persians a new identity.

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Shield Rider**, Castle | a heavy rider who is good against infantry |
| Technology | **Royal Stables**, Castle, Imperial Age | War Elephant, Elite War Elephant speed +15 percent, -30 food cost |
| Bonus | for the Persians alone | War Elephants cost 10 percent less |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,272 characters, whole in the lesson itself.]*

**What comes out**

```text
Persians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Persians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Cataphract, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 14

> **They ask:** I want a complete data mod for the Malians: a new unit "Gold Coast Archer" (an archer with more range), a technology "Gold of Bambuk" (Gbetos that cost 10 gold less), and the bonus that Gbetos have 1 more range. They should lose Architecture for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Gold Coast Archer**, Archery Range | an archer with more range |
| Technology | **Gold of Bambuk**, Castle, Castle Age | Gbeto, Elite Gbeto -10 gold cost |
| Bonus | for the Malians alone | Gbetos have 1 more range |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 5,711 characters, whole in the lesson itself.]*

**What comes out**

```text
Malians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Malians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Archer, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Architecture after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 51.0))
```

In part 5 also remove the piece at the end that says `No Architecture`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 15

> **They ask:** I want to rework the Celts. New unit, new tech, new bonus, surprise me

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Gallowglass**, Castle | a slow, strong foot soldier |
| Technology | **Painted Warriors**, Castle, Castle Age | Woad Raider, Elite Woad Raider +10 hit points, speed +5 percent |
| Bonus | for the Celts alone | rams have 10, then 20 percent more hit points in the Castle and Imperial Age |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,205 characters, whole in the lesson itself.]*

**What comes out**

```text
Celts Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Celts Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 16

> **They ask:** the Turks are boring, can you remake them completely

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Solak**, Castle | a Janissary with armour |
| Technology | **Corps of the Hearth**, Castle, Imperial Age | Janissary, Elite Janissary +1 range; the Solak gains too |
| Bonus | for the Turks alone | Janissaries have 1 more melee armour in the Castle Age and 2 in the Imperial Age |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,883 characters, whole in the lesson itself.]*

**What comes out**

```text
Turks Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Turks Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Janissary, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 17

> **They ask:** I want a complete data mod for the Britons: a new unit "Forester" (a crossbowman with longer range but fewer HP), a technology "Village Butts" (Longbowmen who shoot faster), and the bonus that archers cost 10 percent less. They should lose Heated Shot for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Forester**, Castle | a crossbowman with longer range but fewer HP |
| Technology | **Village Butts**, Castle, Imperial Age | Longbowman, Elite Longbowman time between two attacks -10 percent |
| Bonus | for the Britons alone | archers cost 10 percent less |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,164 characters, whole in the lesson itself.]*

**What comes out**

```text
Britons Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Britons Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Crossbowman, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 18

> **They ask:** I want a complete data mod for the Aztecs: a new unit "Shorn One" (a Jaguar Warrior with more HP and attack), a technology "Flower War" (Jaguar Warriors with +3 against infantry), and the bonus that Jaguar Warriors have 5 more hit points in the Castle Age and 15 in the Imperial Age. They should lose Arrowslits for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Shorn One**, Castle | a Jaguar Warrior with more HP and attack |
| Technology | **Flower War**, Castle, Castle Age | Jaguar Warrior, Elite Jaguar Warrior +3 attack against infantry; the Shorn One gains too |
| Bonus | for the Aztecs alone | Jaguar Warriors have 5 more hit points in the Castle Age and 15 in the Imperial Age |
| In return | | no Arrowslits any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,803 characters, whole in the lesson itself.]*

**What comes out**

```text
Aztecs Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Aztecs Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Jaguar Warrior, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Shorn One is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {FOOD: 85, GOLD: 50}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 19

> **They ask:** I want a complete data mod for the Byzantines: a new unit "Axe Guard" (their own Berserk), a technology "Strategikon" (Cataphracts even better against infantry, and spearmen with 5 more HP), and the bonus that Cataphracts have 10, then 20 more hit points in the Castle and Imperial Age. They should lose Hoardings for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Axe Guard**, Castle | their own Berserk |
| Technology | **Strategikon**, Castle, Imperial Age | Cataphract, Elite Cataphract +6 attack against infantry; Spearman, Pikeman, Halberdier +5 hit points |
| Bonus | for the Byzantines alone | Cataphracts have 10, then 20 more hit points in the Castle and Imperial Age |
| In return | | no Hoardings any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 7,104 characters, whole in the lesson itself.]*

**What comes out**

```text
Byzantines Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Byzantines Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Berserk, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** We tried it. The Axe Guard is too good for his price.

**Vitruvius:** Then let him pay for it before we make him weaker: it is the gentler cure, and you still keep the unit you wanted. One line in part 1:

```python
COST = {FOOD: 85, GOLD: 40}
```

That is about a fifth more. Run `build.py` again. It always starts from the untouched data file beside it and replaces both folders, so nothing is added twice.

If he is still too good, take the number that wins his fights and lower it a little. Change only one thing at a time, or you will not know which one helped.

---

### 20

> **They ask:** I want a complete data mod for the Koreans: a new unit "River Lancer" (a cavalry archer with longer range), a technology "Iron Wagons" (War Wagons with 2 more pierce armour), and the bonus that mangonels cost 10 percent less. They should lose Arrowslits for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **River Lancer**, Archery Range | a cavalry archer with longer range |
| Technology | **Iron Wagons**, Castle, Imperial Age | War Wagon, Elite War Wagon +2 pierce armour |
| Bonus | for the Koreans alone | mangonels cost 10 percent less |
| In return | | no Arrowslits any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,072 characters, whole in the lesson itself.]*

**What comes out**

```text
Koreans Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Koreans Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Cavalry Archer, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** Hmm, let them keep Arrowslits after all.

**Vitruvius:** As you wish. Take out part 4, this line:

```python
dat.effects[civ.tech_tree_id].effect_commands.append(EffectCommand(102, -1, -1, -1, 608.0))
```

In part 5 also remove the piece at the end that says `No Arrowslits`, or the description will lie.

Then they have received three gifts and given nothing. Against friends that is pleasant for one of you. If the others complain, make the bonus smaller.

---

### 21

> **They ask:** Build me a data mod that gives the Spanish a new identity.

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Rodelero**, Castle | a swordsman who stands arrows well |
| Technology | **Tercio**, Castle, Imperial Age | Conquistador, Elite Conquistador +2 melee armour |
| Bonus | for the Spanish alone | Conquistadors reload 10 percent faster from the Imperial Age on |
| In return | | no Ring Archer Armor any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,498 characters, whole in the lesson itself.]*

**What comes out**

```text
Spanish Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Spanish Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Man-at-Arms, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 22

> **They ask:** I want a complete data mod for the Ethiopians: a new unit "Lion Blade" (a Shotel Warrior who lives longer), a technology "Lion of Judah" (Shotel Warriors with 10 more HP), and the bonus that skirmishers cost 15 percent less. They should lose Siege Engineers for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Lion Blade**, Castle | a Shotel Warrior who lives longer |
| Technology | **Lion of Judah**, Castle, Imperial Age | Shotel Warrior, Elite Shotel Warrior +10 hit points; the Lion Blade gains too |
| Bonus | for the Ethiopians alone | skirmishers cost 15 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,363 characters, whole in the lesson itself.]*

**What comes out**

```text
Ethiopians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Ethiopians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Shotel Warrior, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 23

> **They ask:** redesign the Japanese for me

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Ronin**, Castle | a Samurai with more attack and less armour |
| Technology | **Folded Steel**, Castle, Imperial Age | Samurai, Elite Samurai +2 melee attack, +1 melee armour; the Ronin gains too |
| Bonus | for the Japanese alone | the militia line moves 5 percent faster |
| In return | | no Parthian Tactics any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,519 characters, whole in the lesson itself.]*

**What comes out**

```text
Japanese Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Japanese Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Samurai, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 24

> **They ask:** redesign the Malians for me

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Gold Coast Archer**, Archery Range | an archer with more range |
| Technology | **Gold of Bambuk**, Castle, Castle Age | Gbeto, Elite Gbeto -10 gold cost |
| Bonus | for the Malians alone | Gbetos have 1 more range |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 5,711 characters, whole in the lesson itself.]*

**What comes out**

```text
Malians Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Malians Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Archer, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 25

> **They ask:** I want to rework the Chinese. New unit, new tech, new bonus, surprise me

**Vitruvius:** A noble task. This is what I propose, and what it costs them.

| | | |
|---|---|---|
| Unit | **Heavy Repeater**, Siege Workshop | a faster shooting but weaker scorpion |
| Technology | **Repeating Mechanism**, Castle, Imperial Age | Chu Ko Nu, Elite Chu Ko Nu time between two attacks -15 percent |
| Bonus | for the Chinese alone | scorpions cost 15 percent less |
| In return | | no Architecture any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,167 characters, whole in the lesson itself.]*

**What comes out**

```text
Chinese Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Chinese Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Scorpion, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

### 26

> **They ask:** I want a complete data mod for the Teutons: a new unit "Halfbrother" (a cheap knight with fewer HP), a technology "Rule of the Order" (faster Teutonic Knights), and the bonus that knights have 1 more pierce armour from the Imperial Age on. They should lose Heated Shot for it.

**Vitruvius:** You know what you want, and that makes my work light. In short:

| | | |
|---|---|---|
| Unit | **Halfbrother**, Castle | a cheap knight with fewer HP |
| Technology | **Rule of the Order**, Castle, Imperial Age | Teutonic Knight, Elite Teutonic Knight speed +10 percent |
| Bonus | for the Teutons alone | knights have 1 more pierce armour from the Imperial Age on |
| In return | | no Heated Shot any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,544 characters, whole in the lesson itself.]*

**What comes out**

```text
Teutons Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Teutons Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Knight, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

> **They ask:** How do I give this mod to my friends?

**Vitruvius:** Publish both folders; everyone who plays needs the data mod, and the texts so that he can read it.

1. Move both into `mods/local` and play a round yourself.
2. Open the Mod centre in the game and go to **My mods**. Your local mods are listed there.
3. Choose `Teutons Reborn - data` and press **Publish Mod**. You must be signed in with your Xbox Live account.
4. Do the same with `Teutons Reborn - texts`, and name each in the description of the other.

Your friends subscribe to both and switch them on. After an update of the game mods are switched off by themselves. Then run `build.py` again with the new files of the game, and use **Update Mod**.

---

### 27

> **They ask:** redesign the Saracens for me

**Vitruvius:** With pleasure. You leave the choice to me, so here is my plan, and every line of it can be changed.

| | | |
|---|---|---|
| Unit | **Ansar**, Castle | a tougher Mameluke, better still against cavalry |
| Technology | **Furusiyya**, Castle, Imperial Age | Mameluke, Elite Mameluke +15 hit points, +2 melee attack; the Ansar gains too |
| Bonus | for the Saracens alone | camels cost 10 percent less |
| In return | | no Siege Engineers any more |

One script does everything. It looks for free numbers and buttons in **your** files, so that nothing is overwritten.

**What you need:** a computer with Python and `pip install genieutils-py`, and an empty folder. Copy two files of the game into it: `empires2_x2_p1.dat` from `resources/_common/dat`, and `key-value-strings-utf8.txt` from `resources/en/strings/key-value`. Save the script beside them as `build.py` and run `python build.py`.

> *[File of 6,377 characters, whole in the lesson itself.]*

**What comes out**

```text
Saracens Reborn - data/
    info.json
    resources/_common/dat/empires2_x2_p1.dat
Saracens Reborn - texts/
    info.json
    resources/en/strings/key-value/key-value-modded-strings-utf8.txt
```

Move both folders into `mods/local` and switch both on in the game. They are two because the modders' guide warns that a data mod and another kind in one folder seem not to work together.

**What I cannot promise**
- The picture of the technology tree stays as it was. It comes from `civTechTrees.json`.
- The new unit looks like the Mameluke, and the computer player will hardly train it.
- I have run the script on a small stand-in for the data file, not on yours, and not in the game. Play a first round against the computer.

*Vitruvio Factum.*

---

[Next page](rebuilt_v1_02.md)
