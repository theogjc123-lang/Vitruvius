# The language XS: its functions, its laws, and the false friends from C, page 3 of 7

### 290

> **They ask:** Signature of `sqrt`, please.

**Vitruvius:** `float sqrt(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float side = sqrt(144.0);
    xsChatData("The side is " + side);
}
```

---

### 291

> **They ask:** How do I set an AI script goal?

**Vitruvius:** With `xsSetAiScriptGoal`. The goal's number, then true or false.

```xs
void main() {
    xsSetAiScriptGoal(2, true);
}
```

---

### 292

> **They ask:** Signature of `strCharAt`, please.

**Vitruvius:** `string strCharAt(string str, int index)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string first = strCharAt("Roma", 0);
}
```

---

### 293

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> const int cTownCenter = 109;
> int since = -1;
>
> void main() {
>     since = xsArrayCreateInt(9, -1);
> }
>
> rule homeless
>     active
>     minInterval 5
> {
>     int now = xsGetGameTime();
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsGetPlayerInGame(p) == false) {
>             continue;
>         }
>         if (xsGetObjectCount(p, cTownCenter) > 0) {
>             xsArraySetInt(since, p, -1);
>         } else if (since[p] == -1) {
>             xsArraySetInt(since, p, now);
>             xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
>         } else if (now - since[p] >= 180) {
>             xsDeclareVictory(p, false);
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the arrays. There are no square brackets. `xsArrayGetInt(list, i)` reads from an array. All the rest is as you wrote it.

```xs
const int cTownCenter = 109;
int since = -1;

void main() {
    since = xsArrayCreateInt(9, -1);
}

rule homeless
    active
    minInterval 5
{
    int now = xsGetGameTime();
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        if (xsGetObjectCount(p, cTownCenter) > 0) {
            xsArraySetInt(since, p, -1);
        } else if (xsArrayGetInt(since, p) == -1) {
            xsArraySetInt(since, p, now);
            xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
        } else if (now - xsArrayGetInt(since, p) >= 180) {
            xsDeclareVictory(p, false);
        }
    }
}
```

---

### 294

> **They ask:** How many tasks does a kind of unit have?

**Vitruvius:** With `xsGetObjectTaskCount`. It counts the tasks of an object for one player. They are numbered from 0.

```xs
void main() {
    int tasks = xsGetObjectTaskCount(125, 1);
}
```

---

### 295

> **They ask:** Signature of `strIndexOf`, please.

**Vitruvius:** `int strIndexOf(string str, string substring, int fromIndex)`. It gives back an `int`. `fromIndex` may be left out. For example:

```xs
void main() {
    int at = strIndexOf("Ave Caesar", "Caesar");
}
```

---

### 296

> **They ask:** What does `xsChatData("It is " + (20.0 - 0.5));` show in XS?

**Vitruvius:** 19.500000. The first number, 20.0, is a float, and so is the result.

---

### 297

> **They ask:** What does `xsIsObjectAvailable` take and give back?

**Vitruvius:** `bool xsIsObjectAvailable(int objectId, int playerId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsIsObjectAvailable(82, 1)) {
        xsChatData("The Castle Age is here.");
    }
}
```

---

### 298

> **They ask:** In XS, what is the result of `0.9 + 5`?

**Vitruvius:** 5.900000. The first number, 0.9, is a float, and so is the result.

---

### 299

> **They ask:** What does `xsGetUnitType` take and give back?

**Vitruvius:** `int xsGetUnitType(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetUnitType(350) == cObjectTypeBuilding) {
        xsChatData("It will not run away.");
    }
}
```

---

### 300

> **They ask:** What does highFrequency do?

**Vitruvius:** `highFrequency` runs the rule some 60 times in each real second, whatever the speed of the game. It excludes `minInterval` and `maxInterval`: choose one or the other. Use it sparingly.

---

### 301

> **They ask:** My scenario speaks of player 3, but in the lobby he sits elsewhere. How do I find his place?

**Vitruvius:** With `xsGetWorldPlayerId`. It takes the number in the scenario and gives the place in the lobby.

```xs
void main() {
    int slot = xsGetWorldPlayerId(3);
}
```

---

### 302

> **They ask:** What does `xsSetUnitName` take and give back?

**Vitruvius:** `bool xsSetUnitName(int unitId, string name)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitName(101, "Titus Pullo");
}
```

---

### 303

> **They ask:** Which arguments does atan2v have in XS, and in what order?

**Vitruvius:** `float atan2v(vector v)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector way = vector(40.0, 30.0, 0.0);
    float angle = atan2v(way);
}
```

---

### 304

> **They ask:** Do I need break in a switch in XS?

**Vitruvius:** No. A `switch` in XS behaves like a row of `if` and `else if`: only the fitting case runs. So no `break` is written. Put each case in braces.

---

### 305

> **They ask:** xsVectorGetX arguments?

**Vitruvius:** `float xsVectorGetX(vector v)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(12.5, 40.0, 0.0);
    float x = xsVectorGetX(spot);
    xsChatData("x is " + x);
}
```

---

### 306

> **They ask:** How do I remove the spaces behind a text?

**Vitruvius:** With `strTrimEnd`. It cleans the end only.

```xs
void main() {
    string clean = strTrimEnd("Roma  ");
}
```

---

### 307

> **They ask:** forward declaration in xs, example please

**Vitruvius:** Announce the second as `mutable` with a body that only holds the place, and give the real one below. Both must have the same type and the same parameters.

```xs
mutable bool isOdd(int n = 0) {
    return (false);
}

bool isEven(int n = 0) {
    if (n == 0) {
        return (true);
    }
    return (isOdd(n - 1));
}

bool isOdd(int n = 0) {
    if (n == 0) {
        return (false);
    }
    return (isEven(n - 1));
}

void main() {
    if (isEven(10)) {
        xsChatData("Ten is even.");
    }
}
```

---

### 308

> **They ask:** How do I get the copy ID of a unit type?

**Vitruvius:** With `xsGetObjectCopyId`. It reads it for an object and a player.

```xs
void main() {
    int copy = xsGetObjectCopyId(1, 38);
}
```

---

### 309

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> bool isPrime(int number = 0) {
>     if (number < 2) {
>         return false;
>     }
>     int d = 2;
>     while (d * d <= number) {
>         if (number % d == 0) {
>             return false;
>         }
>         d = d + 1;
>     }
>     return true;
> }
>
> void main() {
>     for (i = 2; <= 50) {
>         if (isPrime(i)) {
>             xsChatData("Prime: " + i);
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
bool isPrime(int number = 0) {
    if (number < 2) {
        return (false);
    }
    int d = 2;
    while (d * d <= number) {
        if (number % d == 0) {
            return (false);
        }
        d = d + 1;
    }
    return (true);
}

void main() {
    for (i = 2; <= 50) {
        if (isPrime(i)) {
            xsChatData("Prime: " + i);
        }
    }
}
```

---

### 310

> **They ask:** strInsert arguments?

**Vitruvius:** `string strInsert(string str, int index, string target)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string line = strInsert("Ave Iuli", 4, "amice ");
}
```

---

### 311

> **They ask:** Can one unit show another civilization's name?

**Vitruvius:** With `xsSetUnitCivName`. Yes, this changes what is shown for that unit.

```xs
void main() {
    xsSetUnitCivName(101, "Helvetii");
}
```

---

### 312

> **They ask:** What light is the map in at the moment?

**Vitruvius:** With `xsGetColorMood`. It gives the colour mood, one of the constants that begin with `cColorMood`.

```xs
void main() {
    if (xsGetColorMood() == cColorMoodNight) {
        xsChatData("Light the torches.");
    }
}
```

---

### 313

> **They ask:** To which class does a unit type belong?

**Vitruvius:** With `xsGetObjectClass`. It gives the class of the object, a number from 900 on.

```xs
void main() {
    int family = xsGetObjectClass(1, 38);
}
```

---

### 314

> **They ask:** Can I write a hexadecimal number in XS?

**Vitruvius:** With `hex`. Write it as a text and let this read it.

```xs
void main() {
    int colour = hex("FF", 0);
}
```

---

### 315

> **They ask:** Signature of `xsSetAiSignal`, please.

**Vitruvius:** `void xsSetAiSignal(int signalId, int value, bool useLegacyAi)`. It gives nothing back. `useLegacyAi` may be left out. For example:

```xs
void main() {
    xsSetAiSignal(3, 1);
}
```

---

### 316

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> const int cLoom = 22;
>
> void main() {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         xsEffectAmount(cModifyTech, cLoom, cAttrSetGoldCost, 25, p);
>         xsEffectAmount(cModifyTech, cLoom, cAttrSetTime, 5, p);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
const int cLoom = 22;

void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        xsEffectAmount(cModifyTech, cLoom, cAttrSetGoldCost, 25, p);
        xsEffectAmount(cModifyTech, cLoom, cAttrSetTime, 5, p);
    }
}
```

---

### 317

> **They ask:** What happens if I leave the player out of xsEffectAmount?

**Vitruvius:** It then holds for all players except Gaia. For Gaia there are effects of their own, such as `cGaiaSetAttribute`.

---

### 318

> **They ask:** How do I place units in a ring with XS? Say 12 wolves around the centre.

**Vitruvius:** The angle grows by a twelfth of the circle with each wolf, and sine and cosine turn it into a place. The divisions begin with a float, or all would be rounded to whole tiles.

```xs
const int cWolf = 126;

void main() {
    float middle = 0.5 * xsGetMapWidth();
    int missing = 0;
    for (i = 0; < 12) {
        float angle = radians(30.0 * i);
        float x = middle + 10.0 * cos(angle);
        float y = middle + 10.0 * sin(angle);
        int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
        if (wolf == -1) {
            missing = missing + 1;
        }
    }
    xsChatData("Wolves without a place: " + missing);
}
```

---

### 319

> **They ask:** Signature of `xsGetUnitAttribute`, please.

**Vitruvius:** `float xsGetUnitAttribute(int unitId, int attribute, int damageClassOrEntryMod)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float attack = xsGetUnitAttribute(101, cAttack, cDamageClassMelee);
}
```

---

### 320

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> void sortUp(int list = -1) {
>     int last = xsArrayGetSize(list) - 1;
>     for (int round1 = 0; round1 < last; round1++) {
>         for (int i = 0; i < last; i++) {
>             int a = xsArrayGetInt(list, i);
>             int b = xsArrayGetInt(list, i + 1);
>             if (a > b) {
>                 xsArraySetInt(list, i, b);
>                 xsArraySetInt(list, i + 1, a);
>             }
>         }
>     }
> }
>
> void main() {
>     int list = xsArrayCreateInt(5, 0);
>     for (int i = 0; i < 5; i++) {
>         xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
>     }
>     sortUp(list);
>     for (int i = 0; i < 5; i++) {
>         xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
void sortUp(int list = -1) {
    int last = xsArrayGetSize(list) - 1;
    for (round1 = 0; < last) {
        for (i = 0; < last) {
            int a = xsArrayGetInt(list, i);
            int b = xsArrayGetInt(list, i + 1);
            if (a > b) {
                xsArraySetInt(list, i, b);
                xsArraySetInt(list, i + 1, a);
            }
        }
    }
}

void main() {
    int list = xsArrayCreateInt(5, 0);
    for (i = 0; < 5) {
        xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
    }
    sortUp(list);
    for (i = 0; < 5) {
        xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
    }
}
```

---

### 321

> **They ask:** How do I tell a building from a soldier?

**Vitruvius:** With `xsGetUnitType`. The type says it: `cObjectTypeBuilding` is 80, `cObjectTypeCreatable` is 70.

```xs
void main() {
    if (xsGetUnitType(350) == cObjectTypeBuilding) {
        xsChatData("It will not run away.");
    }
}
```

---

### 322

> **They ask:** reward whoever has most villagers at 15:00

**Vitruvius:** The rule waits for the fifteenth minute, looks for the best, pays and sleeps. If two are equal the lower number wins; say so if you want it otherwise.

```xs
rule harvestFeast
    active
    minInterval 5
{
    if (xsGetGameTime() < 900) {
        return;
    }
    int best = 1;
    int most = -1;
    for (p = 1; <= xsGetNumPlayers()) {
        int count = xsGetObjectCount(p, cVillagerClass);
        if (count > most) {
            most = count;
            best = p;
        }
    }
    float gold = xsPlayerAttribute(best, cAttributeGold);
    gold = gold + 1000.0;
    xsSetPlayerAttribute(best, cAttributeGold, gold);
    xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
    xsDisableSelf();
}
```

---

### 323

> **They ask:** tan arguments?

**Vitruvius:** `float tan(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float slope = tan(0.7854);
}
```

---

### 324

> **They ask:** How do I read the melee attack of one unit on the map?

**Vitruvius:** With `xsGetUnitAttribute`. Attack and armor need the damage class as the last argument.

```xs
void main() {
    float attack = xsGetUnitAttribute(101, cAttack, cDamageClassMelee);
}
```

---

### 325

> **They ask:** How do I add one more building that trains a unit?

**Vitruvius:** Multiply `cTrainLocationsEntryMod` by 32767: that adds an entry at the end, however many there are. Then set `cTrainLocation` for the new one.

---

### 326

> **They ask:** At what angle does one unit stand from another?

**Vitruvius:** With `atan2`. It gives the angle of a point measured from the x axis, from -π to π. Mind the order: y comes first.

```xs
void main() {
    float angle = atan2(30.0, 40.0);
    xsChatData("It stands at " + degrees(angle) + " degrees.");
}
```

---

### 327

> **They ask:** Which arguments does xsGetPlayerName have in XS, and in what order?

**Vitruvius:** `string xsGetPlayerName(int playerId)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    xsChatData("Ave, " + xsGetPlayerName(1) + "!");
}
```

---

### 328

> **They ask:** I want to lower the pierce attack of a unit by 7 in XS. Which value?

**Vitruvius:** -775, with `cAddAttribute` and `cAttack`. Build the number for 7 first and turn the sign of the whole: `(cDamageClassPierce * 256 + 7) * -1`. A minus before the 7 alone would be wrong.

---

### 329

> **They ask:** A quest in three stages with XS: first 10 villagers, then the Feudal Age, then 20 soldiers of the infantry. Player 1.

**Vitruvius:** One number remembers the stage, and `switch` looks only at the task of that stage. It needs no `break`.

```xs
int stage = 0;

rule quest
    active
    minInterval 3
{
    switch (stage) {
        case 0: {
            if (xsGetObjectCount(1, cVillagerClass) >= 10) {
                stage = 1;
                xsChatData("Well done. Now reach the Feudal Age.");
            }
        }
        case 1: {
            if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cFeudalAge) {
                stage = 2;
                xsChatData("Good. Now raise 20 foot soldiers.");
            }
        }
        case 2: {
            if (xsGetObjectCount(1, cInfantryClass) >= 20) {
                xsChatData("The quest is complete. Io triumphe!");
                xsDisableSelf();
            }
        }
    }
}
```

---

### 330

> **They ask:** In XS, what is the result of `1.0 / 3 * 90`?

**Vitruvius:** 30.000000. The first number, 1.0, is a float, and so is the result.

---

### 331

> **They ask:** How many players are in the game?

**Vitruvius:** With `xsGetNumPlayers`. It gives their number. Players count from 1, so a loop over them starts there.

```xs
void main() {
    int players = xsGetNumPlayers();
}
```

---

### 332

> **They ask:** Values of my last task slip into the next one. What do I do?

**Vitruvius:** With `xsResetTaskAmount`. Call this first. It empties the task in hand.

```xs
void main() {
    xsResetTaskAmount();
}
```

---

### 333

> **They ask:** Which number do I give xsEffectAmount to set pierce attack to 7?

**Vitruvius:** 775: the class times 256 plus the value, 3 × 256 + 7. In the script it reads better as `cDamageClassPierce * 256 + 7`, with the attribute `cAttack`.

---

### 334

> **They ask:** why does this xs not load
>
> ```xs
> const int cTownCenter = 109;
> int since = -1;
>
> void main() {
>     since = xsArrayCreateInt(9, -1);
> }
>
> rule homeless
>     active
>     minInterval 5
> {
>     int now = xsGetGameTime();
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         if (xsGetObjectCount(p, cTownCenter) > 0) {
>             xsArraySetInt(since, p, -1);
>         } else if (xsArrayGetInt(since, p) == -1) {
>             xsArraySetInt(since, p, now);
>             xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
>         } else if (now - xsArrayGetInt(since, p) >= 180) {
>             xsDeclareVictory(p, false);
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the exclamation mark. There is no `!` for "not". Compare with `== false`. All the rest is as you wrote it.

```xs
const int cTownCenter = 109;
int since = -1;

void main() {
    since = xsArrayCreateInt(9, -1);
}

rule homeless
    active
    minInterval 5
{
    int now = xsGetGameTime();
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        if (xsGetObjectCount(p, cTownCenter) > 0) {
            xsArraySetInt(since, p, -1);
        } else if (xsArrayGetInt(since, p) == -1) {
            xsArraySetInt(since, p, now);
            xsChatData(xsGetPlayerName(p) + " has three minutes to build a Town Center.");
        } else if (now - xsArrayGetInt(since, p) >= 180) {
            xsDeclareVictory(p, false);
        }
    }
}
```

---

### 335

> **They ask:** How do I check whether two players are allies?

**Vitruvius:** With `xsGetDiplomacy`. It tells how the first stands towards the second. The second may think otherwise, so ask both ways.

```xs
void main() {
    if (xsGetDiplomacy(1, 2) == cDiplomacyAlly && xsGetDiplomacy(2, 1) == cDiplomacyAlly) {
        xsChatData("They are friends, for now.");
    }
}
```

---

### 336

> **They ask:** What does `strToLower` take and give back?

**Vitruvius:** `string strToLower(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    if (strToLower(xsGetPlayerName(1)) == "iulius") {
        xsChatData("Ave, Iuli!");
    }
}
```

---

### 337

> **They ask:** Can a script push a foundation forward?

**Vitruvius:** With `xsSetUnitBuildPoints`. Yes, by setting its build points.

```xs
void main() {
    xsSetUnitBuildPoints(350, 50.0);
}
```

---

### 338

> **They ask:** What is i after for (i = 0; < 5)?

**Vitruvius:** It lives on after the loop and holds 5. XS does not shut it into the loop as C does. You may use the same name in the next loop.

---

### 339

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
>     int list = xsGetPlayerUnitIds(player, family);
>     int best = -1;
>     float least = 9999.0;
>     for (i = 0; < xsArrayGetSize(list)) {
>         int unit = list[i];
>         float way = dist(xsGetUnitPosition(unit), spot);
>         if (way < least) {
>             least = way;
>             best = unit;
>         }
>     }
>     return (best);
> }
>
> void main() {
>     int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
>     if (found != -1) {
>         xsSetUnitCaption(found, "Nearest");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the arrays. There are no square brackets. `xsArrayGetInt(list, i)` reads from an array. All the rest is as you wrote it.

```xs
int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
    int list = xsGetPlayerUnitIds(player, family);
    int best = -1;
    float least = 9999.0;
    for (i = 0; < xsArrayGetSize(list)) {
        int unit = xsArrayGetInt(list, i);
        float way = dist(xsGetUnitPosition(unit), spot);
        if (way < least) {
            least = way;
            best = unit;
        }
    }
    return (best);
}

void main() {
    int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
    if (found != -1) {
        xsSetUnitCaption(found, "Nearest");
    }
}
```

---

### 340

> **They ask:** How do I change one entry in an XS array of yes and no?

**Vitruvius:** With `xsArraySetBool`. The number of the array, the place counted from 0, the new value. The result need not be stored.

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArraySetBool(list, 2, true);
}
```

---

### 341

> **They ask:** Everybody should get Loom for free after 5 minutes. XS, safe against the crash from researching twice.

**Vitruvius:** Researching the same technology twice for a player crashes the game. So it first asks for the state, and only those who do not have it are served.

```xs
const int cLoom = 22;

rule freeLoom
    active
    minInterval 10
{
    if (xsGetGameTime() < 300) {
        return;
    }
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) && (xsGetTechState(cLoom, p) != cTechStateDone)) {
            xsResearchTechnology(cLoom, true, false, p);
        }
    }
    xsDisableSelf();
}
```

---

### 342

> **They ask:** How do I check a technology that belongs to one building only?

**Vitruvius:** With `xsHasResearchedLocalTechnology`. Local technologies are asked of the building, not of the player.

```xs
void main() {
    int building = 350;
    int localTech = 1000;
    if (xsHasResearchedLocalTechnology(building, localTech)) {
        xsChatData("This one is ready.");
    }
}
```

---

### 343

> **They ask:** The game crashes when I chat "50% done".

**Vitruvius:** A lone `%` in `xsChatData` crashes the game, and there is no way to escape it. Write "50 percent". The sign is allowed only in `%d`, for an int that follows.

---

### 344

> **They ask:** Is there a square root in XS?

**Vitruvius:** With `sqrt`. Yes, under its usual name.

```xs
void main() {
    float side = sqrt(144.0);
    xsChatData("The side is " + side);
}
```

---

### 345

> **They ask:** In XS, what is the result of `7 / 2.0`?

**Vitruvius:** 3. The first number, 7, is an int, so each step is cut to a whole number. The true value is 3.5; for that, begin with a float: `7.0 / 2.0` gives 3.500000.

---

### 346

> **They ask:** How do I make something happen every 30 seconds in XS?

**Vitruvius:** With a rule: `rule name active minInterval 30 { ... }`. It returns again and again until you disable it.

---

### 347

> **They ask:** Which arguments does xsGetMapWidth have in XS, and in what order?

**Vitruvius:** `int xsGetMapWidth()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    float middle = xsGetMapWidth();
    middle = middle / 2;
    vector center = xsVectorSet(middle, middle, 0.0);
}
```

---

### 348

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> int found = -1;
>
> int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (i = 0; < xsArrayGetSize(found)) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count = count + 1;
>         }
>     }
>     return (count);
> }
>
> rule holdTheHill
>     active
>     minInterval 5
> {
>     if (found == -1) {
>         found = xsArrayCreateInt(1, -1);
>     }
>     float middle = 0.5 * xsGetMapWidth();
>     vector hill = vector(middle, middle, 0.0);
>     int best = 0;
>     int most = 0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
>         if (men > most) {
>             most = men;
>             best = p;
>         } else if (men == most) {
>             best = 0;
>         }
>     }
>     if (best > 0) {
>         float gold = xsPlayerAttribute(best, cAttributeGold);
>         gold = gold + 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the vector. `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`. All the rest is as you wrote it.

```xs
int found = -1;

int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
    int count = 0;
    xsGetPlayerUnitIds(player, family, found);
    for (i = 0; < xsArrayGetSize(found)) {
        vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
        if (dist(here, spot) <= reach) {
            count = count + 1;
        }
    }
    return (count);
}

rule holdTheHill
    active
    minInterval 5
{
    if (found == -1) {
        found = xsArrayCreateInt(1, -1);
    }
    float middle = 0.5 * xsGetMapWidth();
    vector hill = xsVectorSet(middle, middle, 0.0);
    int best = 0;
    int most = 0;
    for (p = 1; <= xsGetNumPlayers()) {
        int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
        if (men > most) {
            most = men;
            best = p;
        } else if (men == most) {
            best = 0;
        }
    }
    if (best > 0) {
        float gold = xsPlayerAttribute(best, cAttributeGold);
        gold = gold + 10.0;
        xsSetPlayerAttribute(best, cAttributeGold, gold);
    }
}
```

---

### 349

> **They ask:** xsTriggerVariable returns nothing useful in my random map.

**Vitruvius:** It works only in custom scenarios, since a random map has no triggers of that kind. Use a global variable in XS.

---

### 350

> **They ask:** How much time is left on the victory timer?

**Vitruvius:** With `xsGetVictoryTime`. It counts in half seconds, so halve it. Without a timer it gives -1.

```xs
void main() {
    int left = xsGetVictoryTime();
    if (left > 0) {
        xsChatData("Seconds left: " + (left / 2));
    }
}
```

---

### 351

> **They ask:** why does this xs not load
>
> ```xs
> int least(int a, int b) {
>     if (a < b) {
>         return (a);
>     }
>     return (b);
> }
>
> int most(int a, int b) {
>     if (a > b) {
>         return (a);
>     }
>     return (b);
> }
>
> int clamp(int value, int low, int high) {
>     return (least(most(value, low), high));
> }
>
> void main() {
>     xsChatData("Clamped: " + clamp(140, 0, 100));
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

```xs
int least(int a = 0, int b = 0) {
    if (a < b) {
        return (a);
    }
    return (b);
}

int most(int a = 0, int b = 0) {
    if (a > b) {
        return (a);
    }
    return (b);
}

int clamp(int value = 0, int low = 0, int high = 0) {
    return (least(most(value, low), high));
}

void main() {
    xsChatData("Clamped: " + clamp(140, 0, 100));
}
```

---

### 352

> **They ask:** xsGetUnitGroupId arguments?

**Vitruvius:** `int xsGetUnitGroupId(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int formation = xsGetUnitGroupId(101);
}
```

---

### 353

> **They ask:** gold += 100 gives an error. Is that not allowed?

**Vitruvius:** XS has no `+=`, `-=`, `*=` or `/=`. Write it out: `gold = gold + 100;`.

---

### 354

> **They ask:** How do I give the knights of player 2 twenty more hitpoints?

**Vitruvius:** With `xsEffectAmount`. The order is: what to do, to which object, which attribute, how much, for whom. Without a player it holds for everyone but Gaia.

```xs
void main() {
    const int cKnight = 38;
    xsEffectAmount(cAddAttribute, cKnight, cHitpoints, 20, 2);
}
```

---

### 355

> **They ask:** Which arguments does xsReadNetString have in XS, and in what order?

**Vitruvius:** `string xsReadNetString()`. It gives back a `string`. It takes nothing. For example:

```xs
void receive(int sender = 0) {
    xsSetReadNetDataPosition(0);
    xsChatData("They say: " + xsReadNetString());
}

void main() {
    xsSendNetData("receive");
}
```

---

### 356

> **They ask:** xsModifyObjectTasks arguments?

**Vitruvius:** `bool xsModifyObjectTasks(int objectId, int playerId, int taskId, bool edit)`. It gives back a `bool`. `edit` may be left out. For example:

```xs
void main() {
    xsModifyObjectTasks(125, 1, -1);
}
```

---

### 357

> **They ask:** xsArrayCreateVector arguments?

**Vitruvius:** `int xsArrayCreateVector(int size, vector defaultValue, string uniqueName)`. It gives back an `int`. `defaultValue` and `uniqueName` may be left out. For example:

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
}
```

---

### 358

> **They ask:** How do I change one entry in an XS array of numbers with a point?

**Vitruvius:** With `xsArraySetFloat`. The number of the array, the place counted from 0, the new value. The result need not be stored.

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    xsArraySetFloat(list, 2, 2.5);
}
```

---

### 359

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> int found = -1;
>
> int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (i = 0; < xsArrayGetSize(found)) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count += 1;
>         }
>     }
>     return (count);
> }
>
> rule holdTheHill
>     active
>     minInterval 5
> {
>     if (found == -1) {
>         found = xsArrayCreateInt(1, -1);
>     }
>     float middle = 0.5 * xsGetMapWidth();
>     vector hill = xsVectorSet(middle, middle, 0.0);
>     int best = 0;
>     int most = 0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
>         if (men > most) {
>             most = men;
>             best = p;
>         } else if (men == most) {
>             best = 0;
>         }
>     }
>     if (best > 0) {
>         float gold = xsPlayerAttribute(best, cAttributeGold);
>         gold += 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
int found = -1;

int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
    int count = 0;
    xsGetPlayerUnitIds(player, family, found);
    for (i = 0; < xsArrayGetSize(found)) {
        vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
        if (dist(here, spot) <= reach) {
            count = count + 1;
        }
    }
    return (count);
}

rule holdTheHill
    active
    minInterval 5
{
    if (found == -1) {
        found = xsArrayCreateInt(1, -1);
    }
    float middle = 0.5 * xsGetMapWidth();
    vector hill = xsVectorSet(middle, middle, 0.0);
    int best = 0;
    int most = 0;
    for (p = 1; <= xsGetNumPlayers()) {
        int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
        if (men > most) {
            most = men;
            best = p;
        } else if (men == most) {
            best = 0;
        }
    }
    if (best > 0) {
        float gold = xsPlayerAttribute(best, cAttributeGold);
        gold = gold + 10.0;
        xsSetPlayerAttribute(best, cAttributeGold, gold);
    }
}
```

---

### 360

> **They ask:** What does `bitOr` take and give back?

**Vitruvius:** `int bitOr(int x, int y)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int flags = bitOr(1, 4);
}
```

---

### 361

> **They ask:** exp arguments?

**Vitruvius:** `float exp(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float growth = exp(0.5);
}
```

---

### 362

> **They ask:** What does `xsChatData("It is " + (7.0 / 2));` show in XS?

**Vitruvius:** 3.500000. The first number, 7.0, is a float, and so is the result.

---

### 363

> **They ask:** xsObjectHasAction arguments?

**Vitruvius:** `bool xsObjectHasAction(int playerId, int objectOrClassId, int actionId, int targetPlayerId, int targetType, int targetUnitLevel)`. It gives back a `bool`. `targetPlayerId` and `targetType` and `targetUnitLevel` may be left out. For example:

```xs
void main() {
    if (xsObjectHasAction(1, cVillagerClass, cUnitActionBuild)) {
        xsChatData("The masons are at work.");
    }
}
```

---

### 364

> **They ask:** atan2 arguments?

**Vitruvius:** `float atan2(float y, float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = atan2(30.0, 40.0);
    xsChatData("It stands at " + degrees(angle) + " degrees.");
}
```

---

### 365

> **They ask:** Can a for loop in XS take steps of 5?

**Vitruvius:** A `for` always goes one step at a time. Either multiply inside the loop, `i * 2`, or use a `while` and write `i = i + 2;` yourself.

---

### 366

> **They ask:** log2 arguments?

**Vitruvius:** `float log2(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float times = log2(64.0);
}
```

---

### 367

> **They ask:** Does && come before || in XS?

**Vitruvius:** No. In C the `&&` goes first. XS reads from left to right, so `a || b && c` means `(a || b) && c`. Always write the brackets.

---

### 368

> **They ask:** What is xsGetFunctionID good for?

**Vitruvius:** With `xsGetFunctionID`. For nothing in practice. It gives an inner number of a function, and the game seems to keep it for itself.

```xs
void main() {
    int id = xsGetFunctionID("main");
}
```

---

### 369

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cHero 101
>
> rule heroHeals
>     active
>     minInterval 10
> {
>     if (xsDoesUnitExist(cHero) == false) {
>         xsDisableSelf();
>         return;
>     }
>     double full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
>     double health = xsGetUnitHitpoints(cHero);
>     health += 5.0;
>     if (health > full) {
>         health = full;
>     }
>     xsSetUnitHitpoints(cHero, health);
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `double`; the kind is called `float`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cHero = 101;

rule heroHeals
    active
    minInterval 10
{
    if (xsDoesUnitExist(cHero) == false) {
        xsDisableSelf();
        return;
    }
    float full = xsGetObjectAttribute(xsGetUnitOwner(cHero), xsGetUnitObjectId(cHero), cHitpoints);
    float health = xsGetUnitHitpoints(cHero);
    health = health + 5.0;
    if (health > full) {
        health = full;
    }
    xsSetUnitHitpoints(cHero, health);
}
```

---

### 370

> **They ask:** How do I use an XS file in a random map?

**Vitruvius:** Write `#includeXS myscript.xs` at the very top of the `.rms` file. Here the ending belongs to the name. `main()` then runs when the map is made.

---

### 371

> **They ask:** How do I read one character of a text? s[0] does not work.

**Vitruvius:** With `strCharAt`. XS has no square brackets. This takes the text and the place, counted from 0, and gives an empty text beyond the end.

```xs
void main() {
    string first = strCharAt("Roma", 0);
}
```

---

### 372

> **They ask:** How do I replace a word in a text?

**Vitruvius:** With `strReplace`. It gives a new text and leaves the old one alone, so catch the result.

```xs
void main() {
    string line = strReplace("Ave Gaius", "Gaius", "Iulius");
}
```

---

### 373

> **They ask:** Which arguments does xsWriteNetVector have in XS, and in what order?

**Vitruvius:** `int xsWriteNetVector(vector value)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetVector(xsUnsyncGetViewPosition());
}
```

---

### 374

> **They ask:** Signature of `xsReadNetVector`, please.

**Vitruvius:** `vector xsReadNetVector()`. It gives back a `vector`. It takes nothing. For example:

```xs
void receive(int sender = 0) {
    vector spot = xsReadNetVector();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 375

> **They ask:** How do I write `for (int i = 8; i > 4; i--)` in XS?

**Vitruvius:** `for (i = 8; > 4)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 4 times.

---

### 376

> **They ask:** This is half C and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> int closest(int player, int family, vector spot) {
>     int list = xsGetPlayerUnitIds(player, family);
>     int best = -1;
>     double least = 9999.0;
>     for (int i = 0; i < xsArrayGetSize(list); i++) {
>         int unit = list[i];
>         double way = dist(xsGetUnitPosition(unit), spot);
>         if (way < least) {
>             least = way;
>             best = unit;
>         }
>     }
>     return best;
> }
>
> void main() {
>     int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
>     if (found != -1) {
>         xsSetUnitCaption(found, "Nearest");
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
    int list = xsGetPlayerUnitIds(player, family);
    int best = -1;
    float least = 9999.0;
    for (i = 0; < xsArrayGetSize(list)) {
        int unit = xsArrayGetInt(list, i);
        float way = dist(xsGetUnitPosition(unit), spot);
        if (way < least) {
            least = way;
            best = unit;
        }
    }
    return (best);
}

void main() {
    int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
    if (found != -1) {
        xsSetUnitCaption(found, "Nearest");
    }
}
```

---

### 377

> **They ask:** I want to count units including those in the queue.

**Vitruvius:** With `xsGetObjectCountTotal`. This counts the living together with foundations and all that is queued.

```xs
void main() {
    int all = xsGetObjectCountTotal(1, cVillagerClass);
}
```

---

### 378

> **They ask:** How do I read the victory setting of the lobby?

**Vitruvius:** With `xsGetVictoryType`. 0 is standard, 1 conquest, 2 time limit, 3 score and 4 custom. Last Man Standing gives 0 too.

```xs
void main() {
    if (xsGetVictoryType() == 1) {
        xsChatData("Conquest: no quarter.");
    }
}
```

---

### 379

> **They ask:** Which values does i take in `for (i = 10; > 0)` in XS, and how often does the loop run?

**Vitruvius:** 10, 9, 8, 7, 6, 5, 4, 3, 2, 1: 10 times. The 0 itself is not reached. The step is always 1, here downwards.

---

### 380

> **They ask:** Signature of `dist`, please.

**Vitruvius:** `float dist(vector v1, vector v2)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector a = xsGetUnitPosition(101);
    vector b = xsGetUnitPosition(205);
    if (dist(a, b) < 10.0) {
        xsChatData("They see the whites of each other's eyes.");
    }
}
```

---

### 381

> **They ask:** How do I join an array of texts with commas?

**Vitruvius:** With `strJoin`. It makes one text, with the second argument between the parts.

```xs
void main() {
    int parts = xsArrayCreateString(3, "ave");
    string line = strJoin(parts, ", ");
}
```

---

### 382

> **They ask:** May a mutable function have other default values in its second definition?

**Vitruvius:** It may, but do not rely on them: a call can take the defaults of the first and the body of the last. Keep the defaults the same in all of them.

---

### 383

> **They ask:** change the cost of a house from wood to stone

**Vitruvius:** First the wood cost is taken off with -2, then a stone cost is opened with -1, and last it gets its amount.

```xs
const int cHouse = 70;

void main() {
    xsEffectAmount(cMulAttribute, cHouse, cWoodCost, -2);
    xsEffectAmount(cMulAttribute, cHouse, cStoneCost, -1);
    xsEffectAmount(cSetAttribute, cHouse, cStoneCost, 10);
}
```

---

### 384

> **They ask:** Which arguments does xsArrayCreateFloat have in XS, and in what order?

**Vitruvius:** `int xsArrayCreateFloat(int size, float defaultValue, string uniqueName)`. It gives back an `int`. `defaultValue` and `uniqueName` may be left out. For example:

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
}
```

---

### 385

> **They ask:** How do I make a rule run less often once the game is under way?

**Vitruvius:** With `xsSetRuleMinInterval`. It sets a new least pause for the named rule.

```xs
void main() {
    xsSetRuleMinInterval("taxes", 60);
}
```

---

### 386

> **They ask:** why does this xs not load
>
> ```xs
> void main() {
>     for (p = 1; <= xsGetNumPlayers()) {
>         string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
>         line += " leads the " + xsGetPlayerCivName(p);
>         xsChatData(line);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
        line = line + " leads the " + xsGetPlayerCivName(p);
        xsChatData(line);
    }
}
```

---

### 387

> **They ask:** How do I know whom a unit is attacking?

**Vitruvius:** With `xsGetUnitTargetUnitId`. It gives the number of the unit that it has as its target.

```xs
void main() {
    int target = xsGetUnitTargetUnitId(101);
}
```

---

### 388

> **They ask:** How do I halt a unit?

**Vitruvius:** With `xsStopUnit`. It stops it, as the button would.

```xs
void main() {
    xsStopUnit(101);
}
```

---

### 389

> **They ask:** How do I write `for (int i = 0; i < 100; i++)` in XS?

**Vitruvius:** `for (i = 0; < 100)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 100 times.

---

### 390

> **They ask:** This is half C# and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> #define cWolf 126
>
> void main() {
>     double middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (int i = 0; i < 12; i++) {
>         double angle = radians(30.0 * i);
>         double x = middle + 10.0 * cos(angle);
>         double y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, vector(x, y, 0.0));
>         if (wolf == -1) {
>             missing += 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- There is no `double`; the kind is called `float`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cWolf = 126;

void main() {
    float middle = 0.5 * xsGetMapWidth();
    int missing = 0;
    for (i = 0; < 12) {
        float angle = radians(30.0 * i);
        float x = middle + 10.0 * cos(angle);
        float y = middle + 10.0 * sin(angle);
        int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
        if (wolf == -1) {
            missing = missing + 1;
        }
    }
    xsChatData("Wolves without a place: " + missing);
}
```

---

### 391

> **They ask:** How do I find out whether a rule is running at the moment?

**Vitruvius:** With `xsIsRuleEnabled`. It answers true while the named rule is awake.

```xs
void main() {
    if (xsIsRuleEnabled("taxes")) {
        xsChatData("The collectors are on the road.");
    }
}
```

---

### 392

> **They ask:** How do I use functions from another .xs file?

**Vitruvius:** Inside an XS file write `include "tools.xs";`, with no `#` and with a semicolon at the end. `#includeXS` belongs to `.rms` files only.

---

### 393

> **They ask:** Which arguments does xsSetAiScriptGoal have in XS, and in what order?

**Vitruvius:** `bool xsSetAiScriptGoal(int goalId, bool value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetAiScriptGoal(2, true);
}
```

---

### 394

> **They ask:** How do I print a number in the chat?

**Vitruvius:** With `xsChatData`. Join it to a text with `+`, or write `%d` in the text and give an int as the second argument. Never leave any other percent sign in the text, for it crashes the game.

```xs
void main() {
    int score = 42;
    xsChatData("Score: " + score);
    xsChatData("Score: %d", score);
}
```

---

### 395

> **They ask:** How much food is a villager carrying?

**Vitruvius:** With `xsGetUnitAttributeHeld`. It gives the amount. Without the second argument it is the first resource that the unit holds.

```xs
void main() {
    float load = xsGetUnitAttributeHeld(101);
    xsChatData("It carries " + load);
}
```

---

### 396

> **They ask:** What does `xsBreakPoint` take and give back?

**Vitruvius:** `void xsBreakPoint()`. It gives nothing back. It takes nothing. For example:

```xs
void main() {
    int step = 3;
    xsChatData("Step " + step + " reached.");
}
```

---

### 397

> **They ask:** Signature of `xsSetPlayerName`, please.

**Vitruvius:** `bool xsSetPlayerName(int playerId, string name)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetPlayerName(2, "Vercingetorix");
}
```

---

### 398

> **They ask:** Signature of `xsSetUnitProperty`, please.

**Vitruvius:** `bool xsSetUnitProperty(int unitId, int property, float value, int typeOrForce)`. It gives back a `bool`. `typeOrForce` may be left out. For example:

```xs
void main() {
    xsSetUnitProperty(350, cUnitDeletable, 0.0);
}
```

---

### 399

> **They ask:** How do I let night fall slowly?

**Vitruvius:** With `xsSetColorMood`. Give the mood and the seconds of the change.

```xs
void main() {
    xsSetColorMood(cColorMoodNight, 60);
}
```

---

### 400

> **They ask:** How do I set the pierce attack of a unit in XS? It does nothing when I write 5.

**Vitruvius:** Attack and armor carry their damage class inside the number: class times 256, plus the value. So 5 pierce attack is `cDamageClassPierce * 256 + 5`.

---

### 401

> **They ask:** Signature of `xsSetUnitPlayerName`, please.

**Vitruvius:** `bool xsSetUnitPlayerName(int unitId, string name)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitPlayerName(101, "Crassus");
}
```

---

### 402

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> void main() {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
>         line += " leads the " + xsGetPlayerCivName(p);
>         xsChatData(line);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.

The whole script, mended:

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
        line = line + " leads the " + xsGetPlayerCivName(p);
        xsChatData(line);
    }
}
```

---

### 403

> **They ask:** Signature of `bitCastToFloat`, please.

**Vitruvius:** `float bitCastToFloat(int number)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    int sound = 8000;
    float packed = bitCastToFloat(sound);
}
```

---

### 404

> **They ask:** I am used to C. What does XS dislike in this script?
>
> ```xs
> const int cKnight = 38;
>
> rule fortuna
>     active
>     minInterval 120
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         int roll = xsGetRandomNumberLH(1, 7);
>         if (roll == 6) {
>             int knight = xsCreateUnit(cKnight, p, vector(60.0 + p, 60.0, 0.0));
>             if (knight == -1) {
>                 xsChatData("Fortune smiles on " + xsGetPlayerName(p) + ", but there is no room.");
>             } else {
>                 xsChatData("Fortune smiles on " + xsGetPlayerName(p));
>             }
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the vector. `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`. All the rest is as you wrote it.

```xs
const int cKnight = 38;

rule fortuna
    active
    minInterval 120
{
    for (p = 1; <= xsGetNumPlayers()) {
        int roll = xsGetRandomNumberLH(1, 7);
        if (roll == 6) {
            int knight = xsCreateUnit(cKnight, p, xsVectorSet(60.0 + p, 60.0, 0.0));
            if (knight == -1) {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p) + ", but there is no room.");
            } else {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p));
            }
        }
    }
}
```

---

### 405

> **They ask:** How do I show a big message on the screen instead of the chat?

**Vitruvius:** With `xsDisplayInstructions`. The text, for how many seconds, and whose colours the sign wears. After that an icon and the place may follow.

```xs
void main() {
    xsDisplayInstructions("Hold the bridge until nightfall!", 15, 1);
}
```

---

### 406

> **They ask:** What does `xsGetUnitAttributeHeld` take and give back?

**Vitruvius:** `float xsGetUnitAttributeHeld(int unitId, int attributeId)`. It gives back a `float`. `attributeId` may be left out. For example:

```xs
void main() {
    float load = xsGetUnitAttributeHeld(101);
    xsChatData("It carries " + load);
}
```

---

### 407

> **They ask:** What does `log10` take and give back?

**Vitruvius:** `float log10(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float a = log10(1000.0);
}
```

---

### 408

> **They ask:** How do I attach an XS file to a scenario?

**Vitruvius:** Write the name without its ending: `myscript`, in the field `Script Filename` under the `Map` tab.

---

### 409

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
>     int list = xsGetPlayerUnitIds(player, family);
>     int best = -1;
>     float least = 9999.0;
>     for (i = 0; < xsArrayGetSize(list)) {
>         int unit = xsArrayGetInt(list, i);
>         float way = dist(xsGetUnitPosition(unit), spot);
>         if (way < least) {
>             least = way;
>             best = unit;
>         }
>     }
>     return best;
> }
>
> void main() {
>     int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
>     if (found != -1) {
>         xsSetUnitCaption(found, "Nearest");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
int closest(int player = 1, int family = 904, vector spot = cInvalidVector) {
    int list = xsGetPlayerUnitIds(player, family);
    int best = -1;
    float least = 9999.0;
    for (i = 0; < xsArrayGetSize(list)) {
        int unit = xsArrayGetInt(list, i);
        float way = dist(xsGetUnitPosition(unit), spot);
        if (way < least) {
            least = way;
            best = unit;
        }
    }
    return (best);
}

void main() {
    int found = closest(1, cVillagerClass, vector(50.0, 50.0, 0.0));
    if (found != -1) {
        xsSetUnitCaption(found, "Nearest");
    }
}
```

---

### 410

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> void showShares() {
>     double total = 0.0;
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         total += xsPlayerAttribute(p, cAttributeKills);
>     }
>     if (total == 0.0) {
>         xsChatData("No blood has been shed yet.");
>         return;
>     }
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         double share = 100.0 * xsPlayerAttribute(p, cAttributeKills) / total;
>         xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
void showShares() {
    float total = 0.0;
    for (p = 1; <= xsGetNumPlayers()) {
        total = total + xsPlayerAttribute(p, cAttributeKills);
    }
    if (total == 0.0) {
        xsChatData("No blood has been shed yet.");
        return;
    }
    for (p = 1; <= xsGetNumPlayers()) {
        float share = 100.0 * xsPlayerAttribute(p, cAttributeKills) / total;
        xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
    }
}
```

---

### 411

> **They ask:** What does `xsChatData("It is " + (10 / 4.0 * 2));` show in XS?

**Vitruvius:** 4. The first number, 10, is an int, so each step is cut to a whole number. The true value is 5; for that, begin with a float: `10.0 / 4.0 * 2` gives 5.000000.

---

### 412

> **They ask:** xsArraySetString arguments?

**Vitruvius:** `bool xsArraySetString(int arrayId, int index, string value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    xsArraySetString(list, 2, "Roma");
}
```

---

### 413

> **They ask:** How do I hand a number from XS to my triggers?

**Vitruvius:** With `xsSetTriggerVariable`. It writes into the variable with that number, and a trigger can test it. Only in custom scenarios.

```xs
void main() {
    xsSetTriggerVariable(0, 5);
}
```

---

### 414

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cSpearman 93
>
> void main() {
>     for (int i = 0; i < 2; i++) {
>         for (int j = 0; j < 2; j++) {
>             double x = 78.0 + 4 * i;
>             double y = 78.0 + 4 * j;
>             int guard = xsCreateUnit(cSpearman, 0, vector(x, y, 0.0));
>             if (guard == -1) {
>                 xsChatData("No room for a guard at " + x + ", " + y);
>             }
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- There is no `double`; the kind is called `float`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cSpearman = 93;

void main() {
    for (i = 0; < 2) {
        for (j = 0; < 2) {
            float x = 78.0 + 4 * i;
            float y = 78.0 + 4 * j;
            int guard = xsCreateUnit(cSpearman, 0, xsVectorSet(x, y, 0.0));
            if (guard == -1) {
                xsChatData("No room for a guard at " + x + ", " + y);
            }
        }
    }
}
```

---

### 415

> **They ask:** What does `strLastIndexOf` take and give back?

**Vitruvius:** `int strLastIndexOf(string str, string substring, int fromIndex)`. It gives back an `int`. `fromIndex` may be left out. For example:

```xs
void main() {
    int at = strLastIndexOf("a/b/c", "/");
}
```

---

### 416

> **They ask:** Which number do I give xsEffectAmount to set bonus attack against spearmen to 8?

**Vitruvius:** 6920: the class times 256 plus the value, 27 × 256 + 8. In the script it reads better as `cDamageClassSpearmen * 256 + 8`, with the attribute `cAttack`.

---

### 417

> **They ask:** What does `xsChatData("It is " + (10.0 / 4 * 2));` show in XS?

**Vitruvius:** 5.000000. The first number, 10.0, is a float, and so is the result.

---

### 418

> **They ask:** I send the same chat message three times and see it only once.

**Vitruvius:** The chat swallows a message that is the same as the one before. Put something that changes into it, such as the counter: `xsChatData("Hit " + i);`.

---

### 419

> **They ask:** which folder do xs scripts go in

**Vitruvius:** In the game's own folder `AoE2DE\resources\_common\xs`, under any name that ends in `.xs`. To send a script to others in a lobby keep it in your profile or mods folder instead, for the game does not hand out files from its own folder.

---

### 420

> **They ask:** How do I cut the ending .rms off a name?

**Vitruvius:** With `strRemoveSuffix`. It takes a known ending away and gives the rest.

```xs
void main() {
    string name = strRemoveSuffix("italia.rms", ".rms");
}
```

---

### 421

> **They ask:** At what place does a word stand in a text?

**Vitruvius:** With `strIndexOf`. It gives the first place, counted from 0, or -1 if it is not there.

```xs
void main() {
    int at = strIndexOf("Ave Caesar", "Caesar");
}
```

---

[Next page](xs_guide_v1_04.md)
