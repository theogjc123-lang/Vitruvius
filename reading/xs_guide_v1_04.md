# The language XS: its functions, its laws, and the false friends from C, page 4 of 7

### 422

> **They ask:** Do I need a trigger to start main?

**Vitruvius:** The game does, once, when the scenario or map begins. You need no trigger for it.

---

### 423

> **They ask:** Can I set a player once instead of writing it in every call?

**Vitruvius:** With `xsSetContextPlayer`. Yes. Functions that get -1 as the player then take this one. Only `xsEffectAmount` wants -2 for it.

```xs
void main() {
    xsSetContextPlayer(2);
    xsEffectAmount(cAddAttribute, 38, cHitpoints, 10, -2);
}
```

---

### 424

> **They ask:** How do I delete some characters from a text?

**Vitruvius:** With `strRemove`. The text, where to begin, and how many.

```xs
void main() {
    string line = strRemove("Ave amice Iuli", 4, 6);
}
```

---

### 425

> **They ask:** 5.5 % 1 gives 0. How do I get the fraction?

**Vitruvius:** `%` works properly only with ints. For the fraction take `x - floor(x)`.

---

### 426

> **They ask:** What does `xsSetUnitHitpoints` take and give back?

**Vitruvius:** `bool xsSetUnitHitpoints(int unitId, float value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int kind = xsGetUnitObjectId(101);
    int owner = xsGetUnitOwner(101);
    xsSetUnitHitpoints(101, xsGetObjectAttribute(owner, kind, cHitpoints));
}
```

---

### 427

> **They ask:** Tax the rich: every 2 minutes the richest player in gold loses 10 percent and the poorest gets it. In XS.

**Vitruvius:** It finds both, takes a tenth and hands it on. With only one player alive there is nobody to give to, so it does nothing.

```xs
rule robinHood
    active
    minInterval 120
{
    int rich = 0;
    int poor = 0;
    float most = -1.0;
    float least = 9999999.0;
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float gold = xsPlayerAttribute(p, cAttributeGold);
        if (gold > most) {
            most = gold;
            rich = p;
        }
        if (gold < least) {
            least = gold;
            poor = p;
        }
    }
    if (rich == poor) {
        return;
    }
    float share = most / 10;
    xsSetPlayerAttribute(rich, cAttributeGold, most - share);
    xsSetPlayerAttribute(poor, cAttributeGold, least + share);
    xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
}
```

---

### 428

> **They ask:** Research Loom for all players at minute 5 without crashing the ones who already have it.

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

### 429

> **They ask:** strContains arguments?

**Vitruvius:** `bool strContains(string str, string substring)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (strContains(xsGetPlayerName(1), "Caesar")) {
        xsChatData("Hail!");
    }
}
```

---

### 430

> **They ask:** Which data types does XS have?

**Vitruvius:** Five: `int`, `float`, `bool`, `string` and `vector`. There is no `double`, `char` or `long`. Take `float` for the first, and `string` or `int` for the others.

---

### 431

> **They ask:** why does this xs not load
>
> ```xs
> const int cArcher = 4;
>
> int packed(int family, int value) {
>     return (family * 256 + value);
> }
>
> void main() {
>     xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

```xs
const int cArcher = 4;

int packed(int family = 0, int value = 0) {
    return (family * 256 + value);
}

void main() {
    xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
}
```

---

### 432

> **They ask:** xsGetVictoryTimeForSecondaryGameMode arguments?

**Vitruvius:** `int xsGetVictoryTimeForSecondaryGameMode()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int left = xsGetVictoryTimeForSecondaryGameMode();
}
```

---

### 433

> **They ask:** How do I read one entry of an XS array of numbers with a point? list[2] is an error.

**Vitruvius:** With `xsArrayGetFloat`. XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `-1.0`.

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    float third = xsArrayGetFloat(list, 2);
}
```

---

### 434

> **They ask:** robin hood rule xs

**Vitruvius:** It finds both, takes a tenth and hands it on. With only one player alive there is nobody to give to, so it does nothing.

```xs
rule robinHood
    active
    minInterval 120
{
    int rich = 0;
    int poor = 0;
    float most = -1.0;
    float least = 9999999.0;
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float gold = xsPlayerAttribute(p, cAttributeGold);
        if (gold > most) {
            most = gold;
            rich = p;
        }
        if (gold < least) {
            least = gold;
            poor = p;
        }
    }
    if (rich == poor) {
        return;
    }
    float share = most / 10;
    xsSetPlayerAttribute(rich, cAttributeGold, most - share);
    xsSetPlayerAttribute(poor, cAttributeGold, least + share);
    xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
}
```

---

### 435

> **They ask:** xsGetUnitOwner arguments?

**Vitruvius:** `int xsGetUnitOwner(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    xsChatData("It belongs to " + xsGetPlayerName(xsGetUnitOwner(101)));
}
```

---

### 436

> **They ask:** How do I move a player's camera to the battle?

**Vitruvius:** With `xsSetViewPosition`. Player, or -1 for all, then the place. A third number lets it glide there in that time.

```xs
void main() {
    xsSetViewPosition(-1, vector(60.0, 60.0, 0.0), 2);
}
```

---

### 437

> **They ask:** What does `xsChatData("It is " + (2 * 2.75 + 1));` show in XS?

**Vitruvius:** 6. The first number, 2, is an int, so each step is cut to a whole number. The true value is 6.5; for that, begin with a float: `2.0 * 2.75 + 1` gives 6.500000.

---

### 438

> **They ask:** What do active and inactive mean in an XS rule?

**Vitruvius:** They are its state at the start, like a trigger that is on or off. An `inactive` rule sleeps until `xsEnableRule` calls it.

---

### 439

> **They ask:** Which arguments does xsSetUnitPosition have in XS, and in what order?

**Vitruvius:** `bool xsSetUnitPosition(int unitId, vector position, bool checkCollision)`. It gives back a `bool`. `checkCollision` may be left out. For example:

```xs
void main() {
    xsSetUnitPosition(101, vector(60.0, 60.0, 0.0));
}
```

---

### 440

> **They ask:** Can I change the counter of a for loop inside the loop to skip some numbers?

**Vitruvius:** No, the counter must be left alone. Use an `if` with `continue`, or a `while` whose counter you move yourself.

---

### 441

> **They ask:** Which arguments does cos have in XS, and in what order?

**Vitruvius:** `float cos(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = 1.5708;
    float x = 60.0 + 20.0 * cos(angle);
}
```

---

### 442

> **They ask:** How do I get a text of the game by its number?

**Vitruvius:** With `xsGetString`. It gives the text with that ID.

```xs
void main() {
    string text = xsGetString(5083);
}
```

---

### 443

> **They ask:** How do I write `for (int i = 1; i <= 8; i++)` in XS?

**Vitruvius:** `for (i = 1; <= 8)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 8 times.

---

### 444

> **They ask:** How do I read one entry of an XS array of yes and no? list[2] is an error.

**Vitruvius:** With `xsArrayGetBool`. XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `false`.

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArrayGetBool(list, 2);
}
```

---

### 445

> **They ask:** I converted with (float)count and got 0.

**Vitruvius:** No. Casts in brackets do not work in XS and can quietly give 0. Assign the value to a variable of the kind you want: `float f = count;`.

---

### 446

> **They ask:** How do I write 1 << 4 in XS?

**Vitruvius:** With `bitLsh`. It moves the bits to the left by as many places as the second number says.

```xs
void main() {
    int flag = bitLsh(1, 4);
}
```

---

### 447

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing += 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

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

### 448

> **They ask:** xsSetColorMood arguments?

**Vitruvius:** `bool xsSetColorMood(int colorMood, int interval)`. It gives back a `bool`. `interval` may be left out. For example:

```xs
void main() {
    xsSetColorMood(cColorMoodNight, 60);
}
```

---

### 449

> **They ask:** Which arguments does xsGetPlayerAttributeName have in XS, and in what order?

**Vitruvius:** `string xsGetPlayerAttributeName(int stringId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    xsChatData("You lack " + xsGetPlayerAttributeName(cAttributeGold));
}
```

---

### 450

> **They ask:** Signature of `xsCreateFile`, please.

**Vitruvius:** `bool xsCreateFile(bool append)`. It gives back a `bool`. `append` may be left out. For example:

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteInt(7);
        xsCloseFile();
    }
}
```

---

### 451

> **They ask:** I want to lower the bonus attack against infantry of a unit by 10 in XS. Which value?

**Vitruvius:** -266, with `cAddAttribute` and `cAttack`. Build the number for 10 first and turn the sign of the whole: `(cDamageClassInfantry * 256 + 10) * -1`. A minus before the 10 alone would be wrong.

---

### 452

> **They ask:** How do I write `for (int i = 3; i < 4; i++)` in XS?

**Vitruvius:** `for (i = 3; < 4)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 1 time.

---

### 453

> **They ask:** asin arguments?

**Vitruvius:** `float asin(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = asin(0.5);
    xsChatData("The angle is " + degrees(angle));
}
```

---

### 454

> **They ask:** How do I show the name of a technology in the chat?

**Vitruvius:** With `xsGetTechName`. It gives the name as that player sees it.

```xs
void main() {
    xsChatData("Next comes " + xsGetTechName(22, 1));
}
```

---

### 455

> **They ask:** What do I get if I read an array beyond its end?

**Vitruvius:** No crash, but a stand-in: -1 for an int, -1.0 for a float, false for a bool, an empty text for a string and a vector of zeros. If -1 turns up, check the index and whether the array was ever created.

---

### 456

> **They ask:** This is half C and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> void main() {
>     int high = 0;
>     int width = xsGetMapWidth();
>     int height = xsGetMapHeight();
>     for (int x = 0; x < width; x++) {
>         for (int y = 0; y < height; y++) {
>             if (xsGetMapTileAttribute(x, y, cTileElevation) > 3) {
>                 high += 1;
>             }
>         }
>     }
>     double share = 100.0 * high / (width * height);
>     xsChatData("High tiles: " + high + ", that is " + round(share, 1) + " percent of the map.");
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
void main() {
    int high = 0;
    int width = xsGetMapWidth();
    int height = xsGetMapHeight();
    for (x = 0; < width) {
        for (y = 0; < height) {
            if (xsGetMapTileAttribute(x, y, cTileElevation) > 3) {
                high = high + 1;
            }
        }
    }
    float share = 100.0 * high / (width * height);
    xsChatData("High tiles: " + high + ", that is " + round(share, 1) + " percent of the map.");
}
```

---

### 457

> **They ask:** Can XS zoom the camera?

**Vitruvius:** With `xsSetZoom`. Yes, between 0.75, which is far, and 1.25, which is near.

```xs
void main() {
    xsSetZoom(1, 1.25, 3.0);
}
```

---

### 458

> **They ask:** What does `strEndsWith` take and give back?

**Vitruvius:** `bool strEndsWith(string str, string suffix)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (strEndsWith(xsGetMapName(true), ".rms")) {
        xsChatData("A random map.");
    }
}
```

---

### 459

> **They ask:** Signature of `xsGetPlayerCivName`, please.

**Vitruvius:** `string xsGetPlayerCivName(int playerId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    xsChatData("Player 1 leads the " + xsGetPlayerCivName(1));
}
```

---

### 460

> **They ask:** Give every player 200 extra gold at the start of my random map, with XS.

**Vitruvius:** `main` runs once at the start. It reads what each player has and writes the sum, because `xsSetPlayerAttribute` sets and does not add.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        float gold = xsPlayerAttribute(p, cAttributeGold);
        gold = gold + 200.0;
        xsSetPlayerAttribute(p, cAttributeGold, gold);
    }
}
```

---

### 461

> **They ask:** Can I get the angle of a vector without taking it apart?

**Vitruvius:** With `atan2v`. Yes. It does what `atan2` does for a whole vector and ignores the height.

```xs
void main() {
    vector way = vector(40.0, 30.0, 0.0);
    float angle = atan2v(way);
}
```

---

### 462

> **They ask:** xsGetPlayerInGame arguments?

**Vitruvius:** `bool xsGetPlayerInGame(int playerId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p)) {
            xsChatData(xsGetPlayerName(p) + " still stands.");
        }
    }
}
```

---

### 463

> **They ask:** Which arguments does xsGetGarrisonedInUnitId have in XS, and in what order?

**Vitruvius:** `int xsGetGarrisonedInUnitId(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int shelter = xsGetGarrisonedInUnitId(101);
}
```

---

### 464

> **They ask:** Put four spearmen of Gaia in a square around tile 80 80, to guard a relic. XS.

**Vitruvius:** Two small loops, each over -1 and 1, give the four corners.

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

### 465

> **They ask:** xsSetPlayerColor arguments?

**Vitruvius:** `bool xsSetPlayerColor(int playerId, int colorId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetPlayerColor(2, cColorIdPurple);
}
```

---

### 466

> **They ask:** What does `xsClearInstructions` take and give back?

**Vitruvius:** `bool xsClearInstructions(int panelPosition, int playerId)`. It gives back a `bool`. `panelPosition` and `playerId` may be left out. For example:

```xs
void main() {
    xsClearInstructions(cPanelTop);
}
```

---

### 467

> **They ask:** Can I read the seed of the random map?

**Vitruvius:** With `xsGetMapSeed`. Yes. In the editor it gives -1.

```xs
void main() {
    xsChatData("Seed: " + xsGetMapSeed());
}
```

---

### 468

> **They ask:** I wrote this as I would in C#. Turn it into real XS, please.
>
> ```xs
> int found = -1;
>
> int near(int player, int family, vector spot, float reach) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (i = 0; < xsArrayGetSize(found)) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count += 1;
>         }
>     }
>     return count;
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
>         gold += 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.

The whole script, mended:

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

### 469

> **They ask:** How do I change one entry in an XS array of positions?

**Vitruvius:** With `xsArraySetVector`. The number of the array, the place counted from 0, the new value. The result need not be stored.

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    xsArraySetVector(list, 2, vector(10.0, 20.0, 0.0));
}
```

---

### 470

> **They ask:** What does `xsChatData("It is " + (5.5 * 9));` show in XS?

**Vitruvius:** 49.500000. The first number, 5.5, is a float, and so is the result.

---

### 471

> **They ask:** What does `xsChatData("It is " + (1.1 * 45));` show in XS?

**Vitruvius:** 49.500000. The first number, 1.1, is a float, and so is the result.

---

### 472

> **They ask:** xsGetWriteNetDataPosition arguments?

**Vitruvius:** `int xsGetWriteNetDataPosition()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int used = xsGetWriteNetDataPosition();
}
```

---

### 473

> **They ask:** Which arguments does xsReadNetFloat have in XS, and in what order?

**Vitruvius:** `float xsReadNetFloat()`. It gives back a `float`. It takes nothing. For example:

```xs
void receive(int sender = 0) {
    float value = xsReadNetFloat();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 474

> **They ask:** How often can I halve a number before I reach 1?

**Vitruvius:** With `log2`. That is the logarithm to the base 2.

```xs
void main() {
    float times = log2(64.0);
}
```

---

### 475

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> int largest(int list = -1) {
>     int best = list[0];
>     for (i = 1; < xsArrayGetSize(list)) {
>         int value = list[i];
>         if (value > best) {
>             best = value;
>         }
>     }
>     return (best);
> }
>
> void main() {
>     int list = xsArrayCreateInt(4, 0);
>     xsArraySetInt(list, 0, 12);
>     xsArraySetInt(list, 1, 40);
>     xsArraySetInt(list, 2, 7);
>     xsChatData("The largest is " + largest(list));
> }
> ```

**Vitruvius:** This is a habit of other languages: the arrays. There are no square brackets. `xsArrayGetInt(list, i)` reads from an array. All the rest is as you wrote it.

```xs
int largest(int list = -1) {
    int best = xsArrayGetInt(list, 0);
    for (i = 1; < xsArrayGetSize(list)) {
        int value = xsArrayGetInt(list, i);
        if (value > best) {
            best = value;
        }
    }
    return (best);
}

void main() {
    int list = xsArrayCreateInt(4, 0);
    xsArraySetInt(list, 0, 12);
    xsArraySetInt(list, 1, 40);
    xsArraySetInt(list, 2, 7);
    xsChatData("The largest is " + largest(list));
}
```

---

### 476

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> const int cArcher = 4;
>
> int packed(int family = 0, int value = 0) {
>     return family * 256 + value;
> }
>
> void main() {
>     xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
const int cArcher = 4;

int packed(int family = 0, int value = 0) {
    return (family * 256 + value);
}

void main() {
    xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
}
```

---

### 477

> **They ask:** Which arguments does xsGetUnitTargetUnitId have in XS, and in what order?

**Vitruvius:** `int xsGetUnitTargetUnitId(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int target = xsGetUnitTargetUnitId(101);
}
```

---

### 478

> **They ask:** What do I write instead of ! in XS?

**Vitruvius:** XS has no `!` for "not". Write `if (alive == false)`. The sign `!=` does exist.

---

### 479

> **They ask:** How do I save numbers from my game into a file?

**Vitruvius:** With `xsCreateFile`. It opens an `.xsdat` file named after the map or scenario. With false it starts afresh, and left alone it writes on at the end. Close it when you are done.

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteInt(7);
        xsCloseFile();
    }
}
```

---

### 480

> **They ask:** In XS, what is the result of `45 * 1.1`?

**Vitruvius:** 49. The first number, 45, is an int, so each step is cut to a whole number. The true value is 49.5; for that, begin with a float: `45.0 * 1.1` gives 49.500000.

---

### 481

> **They ask:** Why can't I write int add(int a, int b) in XS?

**Vitruvius:** Every parameter needs a value to start with: `int add(int a = 0, int b = 0)`. It is used when the caller leaves the argument out.

---

### 482

> **They ask:** How do I play a sound from XS?

**Vitruvius:** With `xsPlaySound`. Give the name of the sound file or event. The player may follow; -1 is everyone.

```xs
void main() {
    xsPlaySound("horn", -1);
}
```

---

### 483

> **They ask:** How do I read a text back?

**Vitruvius:** With `xsReadString`. It reads what comes next as a text. It does not check whether a text was written there.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsChatData("It says: " + xsReadString());
        xsCloseFile();
    }
}
```

---

### 484

> **They ask:** How do I read until the end of a file?

**Vitruvius:** With `xsGetFileSize`. It gives the size in bytes. Read on while the position is below it.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        while (xsGetFilePosition() < xsGetFileSize()) {
            xsChatData("Value: " + xsReadInt());
        }
        xsCloseFile();
    }
}
```

---

### 485

> **They ask:** How do I send a whole army somewhere by script?

**Vitruvius:** With `xsTaskUnits`. It takes an array of units, the order and the place. The orders begin with `cActionType`.

```xs
void main() {
    int riders = xsGetPlayerUnitIds(2, cCavalryClass);
    xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
}
```

---

### 486

> **They ask:** How do I let a player win by script?

**Vitruvius:** With `xsDeclareVictory`. Give the player and true. With false he is defeated instead.

```xs
void main() {
    xsDeclareVictory(1, true);
}
```

---

### 487

> **They ask:** Write XS that shows each player's share of all kills in percent, without the percent sign crash.

**Vitruvius:** It counts all kills first. The division begins with a float, or every share would be 0, and the word percent stands in place of the sign, which crashes the chat.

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

### 488

> **They ask:** How do I read the caption over a unit?

**Vitruvius:** With `xsGetUnitCaption`. It gives the text that stands over it.

```xs
void main() {
    string words = xsGetUnitCaption(101);
}
```

---

### 489

> **They ask:** What stands in for ~x?

**Vitruvius:** With `bitNot`. It turns every bit of the number over.

```xs
void main() {
    int mask = bitNot(4);
}
```

---

### 490

> **They ask:** Shuffle the numbers 1 to 8 in XS without repeating any.

**Vitruvius:** It fills an array with 1 to 8 and then swaps each place with a random one before it or itself. So every number stays in it exactly once.

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 491

> **They ask:** How much life does one unit have left?

**Vitruvius:** With `xsGetUnitHitpoints`. It gives the present hitpoints of the unit with that number.

```xs
void main() {
    float health = xsGetUnitHitpoints(101);
}
```

---

### 492

> **They ask:** Which arguments does xsIsRuleGroupEnabled have in XS, and in what order?

**Vitruvius:** `bool xsIsRuleGroupEnabled(string ruleGroupName)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsIsRuleGroupEnabled("finale")) {
        xsChatData("The last battle has begun.");
    }
}
```

---

### 493

> **They ask:** Signature of `xsUnitTaskAmount`, please.

**Vitruvius:** `bool xsUnitTaskAmount(int unitId, int taskId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsUnitTaskAmount(101, 0);
}
```

---

### 494

> **They ask:** How do I know which language a player uses?

**Vitruvius:** With `xsGetLocale`. It gives a `cLocale` constant. It differs from one player to the next, so use it only for texts, or the game falls out of sync.

```xs
void main() {
    if (xsGetLocale() == cLocaleItalian) {
        xsChatData("Salve!");
    }
}
```

---

### 495

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, vector(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the vector. `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`. All the rest is as you wrote it.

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

### 496

> **They ask:** Why does 9 * 5.5 give 49 and not 49.5?

**Vitruvius:** In XS the first number decides what kind the result is. If it is an int, everything behind the point is lost, even when a float follows. Put the float first: `5.5 * 9`, or `100.0 * kills / total`. To begin with an int variable, multiply by 1.0 in front: `1.0 * kills / total`.

---

### 497

> **They ask:** How do I draw the player's eye to a unit?

**Vitruvius:** With `xsFlashUnit`. It lets the unit flash, for all or only for the player you name.

```xs
void main() {
    xsFlashUnit(101, 1);
}
```

---

### 498

> **They ask:** I call xsVectorSetX on my vector and nothing changes. Why?

**Vitruvius:** With `xsVectorSetX`. It does not touch the vector that you give it. It returns a new one, so you must catch the result.

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetX(spot, 25.0);
    xsChatData("x is now " + xsVectorGetX(spot));
}
```

---

### 499

> **They ask:** My hero heals 5 hitpoints every 10 seconds, but never above his maximum. Write it in XS. His number on the map is 101.

**Vitruvius:** The full number is read from his kind, so upgrades count too. When he is dead the rule ends itself.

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

### 500

> **They ask:** Which values does i take in `for (i = 1; < 9)` in XS, and how often does the loop run?

**Vitruvius:** 1, 2, 3, 4, 5, 6, 7, 8: 8 times. The 9 itself is not reached. The step is always 1.

---

### 501

> **They ask:** I want to lower the bonus attack against spearmen of a unit by 8 in XS. Which value?

**Vitruvius:** -6920, with `cAddAttribute` and `cAttack`. Build the number for 8 first and turn the sign of the whole: `(cDamageClassSpearmen * 256 + 8) * -1`. A minus before the 8 alone would be wrong.

---

### 502

> **They ask:** quest log for player 1 with stages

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

### 503

> **They ask:** Which arguments does xsGetObjectTaskCount have in XS, and in what order?

**Vitruvius:** `int xsGetObjectTaskCount(int objectId, int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int tasks = xsGetObjectTaskCount(125, 1);
}
```

---

### 504

> **They ask:** How do I get the name of a resource as text?

**Vitruvius:** With `xsGetPlayerAttributeName`. It takes the resource's number.

```xs
void main() {
    xsChatData("You lack " + xsGetPlayerAttributeName(cAttributeGold));
}
```

---

### 505

> **They ask:** In XS, what is the result of `12 / 5 + 0.5`?

**Vitruvius:** 2. The first number, 12, is an int, so each step is cut to a whole number. The true value is 2.9; for that, begin with a float: `12.0 / 5 + 0.5` gives 2.900000.

---

### 506

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cLoom 22
>
> void main() {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         xsEffectAmount(cModifyTech, cLoom, cAttrSetGoldCost, 25, p);
>         xsEffectAmount(cModifyTech, cLoom, cAttrSetTime, 5, p);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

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

### 507

> **They ask:** rule that gets faster over time

**Vitruvius:** The rule sets its own pause anew after each run and stops shortening it at 10.

```xs
const int cSheep = 594;
int pause = 60;

rule flock
    active
    minInterval 60
{
    int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
    if (sheep == -1) {
        xsChatData("The pasture is full.");
    }
    if (pause > 10) {
        pause = pause - 5;
        xsSetRuleMinIntervalSelf(pause);
    }
}
```

---

### 508

> **They ask:** xsArrayGetString arguments?

**Vitruvius:** `string xsArrayGetString(int arrayId, int index)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    string third = xsArrayGetString(list, 2);
}
```

---

### 509

> **They ask:** What does xsGetTurn count?

**Vitruvius:** With `xsGetTurn`. The ticks of the game. They may differ between a game and its replay, so build nothing upon them.

```xs
void main() {
    int tick = xsGetTurn();
}
```

---

### 510

> **They ask:** Can a rule have highFrequency and minInterval together?

**Vitruvius:** `highFrequency` runs the rule some 60 times in each real second, whatever the speed of the game. It excludes `minInterval` and `maxInterval`: choose one or the other. Use it sparingly.

---

### 511

> **They ask:** I wrote this as I would in C#. Turn it into real XS, please.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         double food = xsPlayerAttribute(p, cAttributeFood);
>         food += 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `!` for "not". Compare with `== false`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
rule breadForAll
    active
    minInterval 60
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float food = xsPlayerAttribute(p, cAttributeFood);
        food = food + 50.0;
        xsSetPlayerAttribute(p, cAttributeFood, food);
    }
}
```

---

### 512

> **They ask:** sin() wants radians and I think in degrees.

**Vitruvius:** This turns degrees into radians.

```xs
void main() {
    float y = sin(radians(30.0));
}
```

---

### 513

> **They ask:** This is half C and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> int largest(int list) {
>     int best = list[0];
>     for (int i = 1; i < xsArrayGetSize(list); i++) {
>         int value = list[i];
>         if (value > best) {
>             best = value;
>         }
>     }
>     return best;
> }
>
> void main() {
>     int list = xsArrayCreateInt(4, 0);
>     xsArraySetInt(list, 0, 12);
>     xsArraySetInt(list, 1, 40);
>     xsArraySetInt(list, 2, 7);
>     xsChatData("The largest is " + largest(list));
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.

The whole script, mended:

```xs
int largest(int list = -1) {
    int best = xsArrayGetInt(list, 0);
    for (i = 1; < xsArrayGetSize(list)) {
        int value = xsArrayGetInt(list, i);
        if (value > best) {
            best = value;
        }
    }
    return (best);
}

void main() {
    int list = xsArrayCreateInt(4, 0);
    xsArraySetInt(list, 0, 12);
    xsArraySetInt(list, 1, 40);
    xsArraySetInt(list, 2, 7);
    xsChatData("The largest is " + largest(list));
}
```

---

### 514

> **They ask:** How do I give one single soldier a name of his own?

**Vitruvius:** With `xsSetUnitName`. It names that unit only; the others of its kind keep theirs.

```xs
void main() {
    xsSetUnitName(101, "Titus Pullo");
}
```

---

### 515

> **They ask:** No error, yet the result is cut off somewhere. Can you find it?
>
> ```xs
> void showShares() {
>     float total = 0.0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         total = total + xsPlayerAttribute(p, cAttributeKills);
>     }
>     if (total == 0.0) {
>         xsChatData("No blood has been shed yet.");
>         return;
>     }
>     for (p = 1; <= xsGetNumPlayers()) {
>         float share = 100 * xsPlayerAttribute(p, cAttributeKills) / total;
>         xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: whole numbers in a sum. The first number of a product decides its kind. `30 * i` with an int in front is cut to a whole number, and so is all that follows; `30.0 * i` is not. All the rest is as you wrote it.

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

### 516

> **They ask:** This is half C# and half XS. Make it all XS, and tell me what you changed.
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
>         d += 1;
>     }
>     return true;
> }
>
> void main() {
>     for (int i = 2; i <= 50; i++) {
>         if (isPrime(i)) {
>             xsChatData("Prime: " + i);
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- What `return` gives back must stand in round brackets.

The whole script, mended:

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

### 517

> **They ask:** Signature of `xsReadString`, please.

**Vitruvius:** `string xsReadString()`. It gives back a `string`. It takes nothing. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsChatData("It says: " + xsReadString());
        xsCloseFile();
    }
}
```

---

### 518

> **They ask:** How do I rename player 2 to Vercingetorix?

**Vitruvius:** With `xsSetPlayerName`. It sets the name for the rest of this game.

```xs
void main() {
    xsSetPlayerName(2, "Vercingetorix");
}
```

---

### 519

> **They ask:** My loop prints "hit" only one time although it runs five times.

**Vitruvius:** The chat swallows a message that is the same as the one before. Put something that changes into it, such as the counter: `xsChatData("Hit " + i);`.

---

### 520

> **They ask:** How do I remove the third train location of a unit?

**Vitruvius:** Multiply `cTrainLocationsEntryMod` by -3. Deleting counts from -1, so -1 is the first and -3 the third.

---

### 521

> **They ask:** How often may I send data between the machines?

**Vitruvius:** With `xsSendNetData`. At most four times a second for each player, and 256 bytes at once. Your function is called on every machine with the number of the sender, and must take one int.

```xs
void receive(int sender = 0) {
    xsChatData("Word from player " + sender);
}

void main() {
    xsResetNetData();
    xsSendNetData("receive");
}
```

---

### 522

> **They ask:** This is half C# and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> #define cHero 101
>
> rule heroHeals
>     active
>     minInterval 10
> {
>     if (!xsDoesUnitExist(cHero)) {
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
- There is no `!` for "not". Compare with `== false`.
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

### 523

> **They ask:** I want to lower the bonus attack against cavalry of a unit by 25 in XS. Which value?

**Vitruvius:** -2073, with `cAddAttribute` and `cAttack`. Build the number for 25 first and turn the sign of the whole: `(cDamageClassCavalry * 256 + 25) * -1`. A minus before the 25 alone would be wrong.

---

### 524

> **They ask:** Must I close a file?

**Vitruvius:** With `xsCloseFile`. Yes, when you have written or read all you want.

```xs
void main() {
    if (xsCreateFile(true)) {
        xsWriteInt(1);
        xsCloseFile();
    }
}
```

---

### 525

> **They ask:** Can I declare two variables in one line?

**Vitruvius:** XS takes one variable for each declaration. Write `int a = 1;` and then `int b = 2;`.

---

### 526

> **They ask:** I set a food cost on Loom and nothing happens.

**Vitruvius:** `cModifyTech` changes only the amounts of resources that the technology already costs. Loom costs gold, so a food cost is ignored.

---

### 527

> **They ask:** What does `xsChatData("It is " + (3 / 4));` show in XS?

**Vitruvius:** 0. The first number, 3, is an int, so each step is cut to a whole number. The true value is 0.75; for that, begin with a float: `3.0 / 4` gives 0.750000.

---

### 528

> **They ask:** XS function: is a number prime? And print the primes up to 50.

**Vitruvius:** It tries all divisors whose square is not above the number.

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

### 529

> **They ask:** Which arguments does xsSetReadNetDataPosition have in XS, and in what order?

**Vitruvius:** `bool xsSetReadNetDataPosition(int position)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetReadNetDataPosition(0);
}
```

---

### 530

> **They ask:** Let night fall slowly at minute 20 and morning come at minute 30, in XS.

**Vitruvius:** Two rules, one for each change. Both let the light change over a whole minute and then sleep.

```xs
rule nightfall
    active
    minInterval 5
{
    if (xsGetGameTime() >= 1200) {
        xsSetColorMood(cColorMoodNight, 60);
        xsDisableSelf();
    }
}

rule morning
    active
    minInterval 5
{
    if (xsGetGameTime() >= 1800) {
        xsSetColorMood(cColorMoodDefault, 60);
        xsDisableSelf();
    }
}
```

---

### 531

> **They ask:** Which arguments does xsUnsyncGetLocalPlayerId have in XS, and in what order?

**Vitruvius:** `int xsUnsyncGetLocalPlayerId()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int me = xsUnsyncGetLocalPlayerId();
}
```

---

### 532

> **They ask:** How far are two units apart?

**Vitruvius:** Give it two positions and it tells the distance in tiles.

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

### 533

> **They ask:** return x; gives an error in XS. Why?

**Vitruvius:** The value must stand in round brackets: `return (x);`. That holds even for a single number.

---

### 534

> **They ask:** How do I make an array of texts in XS?

**Vitruvius:** With `xsArrayCreateString`. Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.

```xs
void main() {
    int list = xsArrayCreateString(8, "");
}
```

---

### 535

> **They ask:** Do I have to include Constants.xs to use names like cAttributeGold?

**Vitruvius:** No include is needed. The game knows all the constants of `Constants.xs` in every XS script.

---

### 536

> **They ask:** int a = 1000000000; is an error. Is that too large?

**Vitruvius:** Written out, a number may have nine digits at most. Larger ones up to 2,147,483,647 you reach by reckoning: `int a = 500000000 * 2;`.

---

### 537

> **They ask:** Which arguments does xsVectorSetZ have in XS, and in what order?

**Vitruvius:** `vector xsVectorSetZ(vector v, float z)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetZ(spot, 1.0);
}
```

---

### 538

> **They ask:** Translate this C-like code to XS for Age of Empires II.
>
> ```xs
> void sortUp(int list) {
>     int last = xsArrayGetSize(list) - 1;
>     for (int round1 = 0; round1 < last; round1++) {
>         for (int i = 0; i < last; i++) {
>             int a = list[i];
>             int b = list[i + 1];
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

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- Every parameter needs a value to start with, as in `int list = -1`.
- There are no square brackets. `xsArrayGetInt(list, i)` reads from an array.

The whole script, mended:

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

### 539

> **They ask:** Can I debug XS with a break point?

**Vitruvius:** With `xsBreakPoint`. The function exists, but it is no help to us, and in earlier versions it crashed the game. Write to the chat instead.

```xs
void main() {
    int step = 3;
    xsChatData("Step " + step + " reached.");
}
```

---

### 540

> **They ask:** How do I empty the network buffer before I write into it?

**Vitruvius:** With `xsResetNetData`. With this. Do it before each message.

```xs
void main() {
    xsResetNetData();
}
```

---

### 541

> **They ask:** Signature of `xsResetTaskAmount`, please.

**Vitruvius:** `void xsResetTaskAmount()`. It gives nothing back. It takes nothing. For example:

```xs
void main() {
    xsResetTaskAmount();
}
```

---

### 542

> **They ask:** xsVectorNormalize arguments?

**Vitruvius:** `vector xsVectorNormalize(vector v)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector here = vector(10.0, 10.0, 0.0);
    vector there = vector(50.0, 40.0, 0.0);
    vector step = xsVectorNormalize(there - here);
}
```

---

### 543

> **They ask:** Is there a bitwise exclusive or?

**Vitruvius:** With `bitXor`. Yes, as a function. The sign `^` is unknown to XS.

```xs
void main() {
    int changed = bitXor(6, 3);
}
```

---

### 544

> **They ask:** Can a rule change its own priority?

**Vitruvius:** With `xsSetRulePrioritySelf`. Yes, with this, and only from inside the rule itself.

```xs
rule sentry
    active
    minInterval 30
{
    xsSetRulePrioritySelf(10);
}
```

---

### 545

> **They ask:** strReverse arguments?

**Vitruvius:** `string strReverse(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string back = strReverse("Roma");
}
```

---

### 546

> **They ask:** How do I check whether a text contains a word?

**Vitruvius:** With `strContains`. It answers true if the second text is found in the first.

```xs
void main() {
    if (strContains(xsGetPlayerName(1), "Caesar")) {
        xsChatData("Hail!");
    }
}
```

---

### 547

> **They ask:** why does this xs not load
>
> ```xs
> rule robinHood
>     active
>     minInterval 120
> {
>     int rich = 0;
>     int poor = 0;
>     float most = -1.0;
>     float least = 9999999.0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (!xsGetPlayerInGame(p)) {
>             continue;
>         }
>         float gold = xsPlayerAttribute(p, cAttributeGold);
>         if (gold > most) {
>             most = gold;
>             rich = p;
>         }
>         if (gold < least) {
>             least = gold;
>             poor = p;
>         }
>     }
>     if (rich == poor) {
>         return;
>     }
>     float share = most / 10;
>     xsSetPlayerAttribute(rich, cAttributeGold, most - share);
>     xsSetPlayerAttribute(poor, cAttributeGold, least + share);
>     xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
> }
> ```

**Vitruvius:** This is a habit of other languages: the exclamation mark. There is no `!` for "not". Compare with `== false`. All the rest is as you wrote it.

```xs
rule robinHood
    active
    minInterval 120
{
    int rich = 0;
    int poor = 0;
    float most = -1.0;
    float least = 9999999.0;
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float gold = xsPlayerAttribute(p, cAttributeGold);
        if (gold > most) {
            most = gold;
            rich = p;
        }
        if (gold < least) {
            least = gold;
            poor = p;
        }
    }
    if (rich == poor) {
        return;
    }
    float share = most / 10;
    xsSetPlayerAttribute(rich, cAttributeGold, most - share);
    xsSetPlayerAttribute(poor, cAttributeGold, least + share);
    xsChatData("The rich have paid " + round(share, 0) + " gold to the poor.");
}
```

---

### 548

> **They ask:** what line goes in the .rms to load my xs

**Vitruvius:** Write `#includeXS myscript.xs` at the very top of the `.rms` file. Here the ending belongs to the name. `main()` then runs when the map is made.

---

### 549

> **They ask:** Can I write list[i] in XS?

**Vitruvius:** XS has no square brackets. `xsArrayCreateInt(5, 0)` makes an array and gives you its number. You keep that number in an `int` and use it with `xsArrayGetInt(list, i)` and `xsArraySetInt(list, i, value)`. Places count from 0.

---

### 550

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int record = 0;
>
> string book() {
>     return "my_scenario";
> }
>
> void loadRecord() {
>     if (xsOpenFile(book())) {
>         record = xsReadInt();
>         xsCloseFile();
>     }
> }
>
> void saveRecord(int score = 0) {
>     if (score <= record) {
>         return;
>     }
>     record = score;
>     if (xsCreateFile(false)) {
>         xsWriteInt(record);
>         xsCloseFile();
>     }
> }
>
> void main() {
>     loadRecord();
>     xsChatData("The record stands at " + record);
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
int record = 0;

string book() {
    return ("my_scenario");
}

void loadRecord() {
    if (xsOpenFile(book())) {
        record = xsReadInt();
        xsCloseFile();
    }
}

void saveRecord(int score = 0) {
    if (score <= record) {
        return;
    }
    record = score;
    if (xsCreateFile(false)) {
        xsWriteInt(record);
        xsCloseFile();
    }
}

void main() {
    loadRecord();
    xsChatData("The record stands at " + record);
}
```

---

### 551

> **They ask:** What does `xsGetObjectCountTotal` take and give back?

**Vitruvius:** `int xsGetObjectCountTotal(int playerId, int objectOrClassId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int all = xsGetObjectCountTotal(1, cVillagerClass);
}
```

---

### 552

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> const int cSheep = 594;
> int pause = 60;
>
> rule flock
>     active
>     minInterval 60
> {
>     int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
>     if (sheep == -1) {
>         xsChatData("The pasture is full.");
>     }
>     if (pause > 10) {
>         pause -= 5;
>         xsSetRuleMinIntervalSelf(pause);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
const int cSheep = 594;
int pause = 60;

rule flock
    active
    minInterval 60
{
    int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
    if (sheep == -1) {
        xsChatData("The pasture is full.");
    }
    if (pause > 10) {
        pause = pause - 5;
        xsSetRuleMinIntervalSelf(pause);
    }
}
```

---

### 553

> **They ask:** How does XS read a signal from an AI?

**Vitruvius:** With `xsGetAiSignal`. It gives the value of that signal.

```xs
void main() {
    int signal = xsGetAiSignal(3);
}
```

---

### 554

> **They ask:** How do I make an array of numbers with a point in XS?

**Vitruvius:** With `xsArrayCreateFloat`. Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
}
```

---

### 555

> **They ask:** My XS array of whole numbers is too short. Can it grow?

**Vitruvius:** With `xsArrayResizeInt`. Yes. Give the number of the array and the new length.

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    xsArrayResizeInt(list, 16);
}
```

---

### 556

> **They ask:** Where is a unit going?

**Vitruvius:** With `xsGetUnitMoveTarget`. It gives the place towards which the unit walks.

```xs
void main() {
    vector goal = xsGetUnitMoveTarget(101);
}
```

---

[Next page](xs_guide_v1_05.md)
