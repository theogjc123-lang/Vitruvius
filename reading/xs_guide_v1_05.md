# The language XS: its functions, its laws, and the false friends from C, page 5 of 7

### 557

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> void main() {
>     for (p = 1; <= xsGetNumPlayers()) {
>         float gold = (float)(xsPlayerAttribute(p, cAttributeGold));
>         gold = gold + 200.0;
>         xsSetPlayerAttribute(p, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the casts. Casts such as `(int)` do not work. An assignment turns one kind into the other by itself. All the rest is as you wrote it.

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

### 558

> **They ask:** What does `xsChatData("It is " + (2.75 * 2 + 1));` show in XS?

**Vitruvius:** 6.500000. The first number, 2.75, is a float, and so is the result.

---

### 559

> **They ask:** What does `xsGetUnitCaption` take and give back?

**Vitruvius:** `string xsGetUnitCaption(int unitId)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string words = xsGetUnitCaption(101);
}
```

---

### 560

> **They ask:** Which arguments does xsArrayResizeString have in XS, and in what order?

**Vitruvius:** `bool xsArrayResizeString(int arrayId, int newSize)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    xsArrayResizeString(list, 16);
}
```

---

### 561

> **They ask:** Signature of `xsGetObjectClass`, please.

**Vitruvius:** `int xsGetObjectClass(int playerId, int objectId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int family = xsGetObjectClass(1, 38);
}
```

---

### 562

> **They ask:** xsWriteNetString arguments?

**Vitruvius:** `int xsWriteNetString(string value)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetString("Ad arma!");
}
```

---

### 563

> **They ask:** Which arguments does xsSetWriteNetDataPosition have in XS, and in what order?

**Vitruvius:** `bool xsSetWriteNetDataPosition(int position)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetWriteNetDataPosition(0);
}
```

---

### 564

> **They ask:** How do I take a task away from a unit type? Is it xsRemoveTask?

**Vitruvius:** `xsRemoveTask` is outdated. Use `xsModifyObjectTasks` with a number below 0: -1 removes the first task, -2 the second.

```xs
void main() {
    xsModifyObjectTasks(125, 1, -1);
}
```

---

### 565

> **They ask:** Which arguments does xsSetStrategicNumber have in XS, and in what order?

**Vitruvius:** `void xsSetStrategicNumber(int id, int value)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetStrategicNumber(117, 40);
}
```

---

### 566

> **They ask:** How do I make an array of whole numbers in XS?

**Vitruvius:** With `xsArrayCreateInt`. Give its length and the value that fills it at first. You get back the number of the array, always an `int`, whatever is inside. Make it once and not in a rule, for arrays never go away.

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
}
```

---

### 567

> **They ask:** How do I switch the chat between players off?

**Vitruvius:** With `xsSetChatToPlayer`. It turns the local player's chat towards one player on or off. Use it together with a change of diplomacy.

```xs
void main() {
    xsSetChatToPlayer(2, false);
}
```

---

### 568

> **They ask:** What is the context player?

**Vitruvius:** With `xsGetContextPlayer`. The player whom the functions mean when you give them -1 as the player. This tells who it is now.

```xs
void main() {
    int now = xsGetContextPlayer();
}
```

---

### 569

> **They ask:** What does `xsGetUnitGatherPoint` take and give back?

**Vitruvius:** `vector xsGetUnitGatherPoint(int buildingId)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector flag = xsGetUnitGatherPoint(350);
}
```

---

### 570

> **They ask:** How do I know that somebody is only watching a replay?

**Vitruvius:** With `xsUnsyncIsSandboxMode`. It is true in replays, and in campaigns played in sandbox mode.

```xs
void main() {
    if (xsUnsyncIsSandboxMode()) {
        xsChatData("The past cannot be changed.");
    }
}
```

---

### 571

> **They ask:** Signature of `xsGetAiScriptGoal`, please.

**Vitruvius:** `bool xsGetAiScriptGoal(int goalId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetAiScriptGoal(2)) {
        xsChatData("The AI has reached its goal.");
    }
}
```

---

### 572

> **They ask:** How do I test the beginning of a string?

**Vitruvius:** With `strStartsWith`. It answers true if the text begins so.

```xs
void main() {
    bool roman = strStartsWith("Roma aeterna", "Roma");
}
```

---

### 573

> **They ask:** How do I write `for (int i = 0; i < 5; i++)` in XS?

**Vitruvius:** `for (i = 0; < 5)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 5 times.

---

### 574

> **They ask:** why does this xs not load
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsGetPlayerInGame(p) == false) {
>             continue;
>         }
>         float food = xsPlayerAttribute(p, cAttributeFood);
>         food += 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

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

### 575

> **They ask:** How do I write a message in the player's own colour?

**Vitruvius:** With `xsGetPlayerColorTag`. It gives the tag, such as `<RED>`, which you put before the text.

```xs
void main() {
    xsChatData(xsGetPlayerColorTag(1) + xsGetPlayerName(1) + " has taken the hill.");
}
```

---

### 576

> **They ask:** Does int x = 3.9; round up?

**Vitruvius:** Simply assign it: `int whole = 3.9;` gives 3. It is cut off, not rounded. To round first, use `round(x, 0)`, and to go up, `xsCeilToInt(x)`.

---

### 577

> **They ask:** Why can I not multiply an attack by 4 in one step?

**Vitruvius:** The value beside the damage class may be 255 at most, and it counts in hundredths, so 2.55 is the limit. Double it twice.

---

### 578

> **They ask:** What does `xsVectorGetY` take and give back?

**Vitruvius:** `float xsVectorGetY(vector v)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(12.5, 40.0, 0.0);
    float y = xsVectorGetY(spot);
    xsChatData("y is " + y);
}
```

---

### 579

> **They ask:** How do I know where the player is looking?

**Vitruvius:** With `xsUnsyncGetViewPosition`. It gives the place on this machine only, so it must not decide anything in a game with others.

```xs
void main() {
    vector view = xsUnsyncGetViewPosition();
}
```

---

### 580

> **They ask:** How do I know how long a rule has been running?

**Vitruvius:** Inside the body of a rule, `cActivationTime` holds the second in which it was activated. So `xsGetGameTime() - cActivationTime` is its age.

---

### 581

> **They ask:** When is an XS array deleted?

**Vitruvius:** Never, and that is the danger: each run leaves another array behind and the memory fills. Create it once, in `main` or outside all functions, and use it again.

---

### 582

> **They ask:** How do I move a position along y only?

**Vitruvius:** With `xsVectorSetY`. It returns a copy of the vector with another y. Put the copy back into your variable.

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetY(spot, xsVectorGetY(spot) + 5.0);
}
```

---

### 583

> **They ask:** Can XS read a strategic number?

**Vitruvius:** With `xsGetStrategicNumber`. Yes, by its number, from the AI that runs the script.

```xs
void main() {
    int percent = xsGetStrategicNumber(117);
}
```

---

### 584

> **They ask:** cheaper and faster loom in xs

**Vitruvius:** `cModifyTech` changes a technology. Loom already costs gold, so its amount can be set.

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

### 585

> **They ask:** Does xsGetRandomNumberLH(1, 6) ever give 6?

**Vitruvius:** No. The upper end is left out, so it gives 1 to 5. For a die write `xsGetRandomNumberLH(1, 7)`.

---

### 586

> **They ask:** Signature of `ceil`, please.

**Vitruvius:** `float ceil(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float rows = ceil(7.2);
}
```

---

### 587

> **They ask:** Which arguments does bitAnd have in XS, and in what order?

**Vitruvius:** `int bitAnd(int x, int y)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int both = bitAnd(5, 3);
}
```

---

### 588

> **They ask:** How do I write `for (int i = 1; i < 9; i++)` in XS?

**Vitruvius:** `for (i = 1; < 9)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 8 times.

---

### 589

> **They ask:** Signature of `xsEnableRule`, please.

**Vitruvius:** `void xsEnableRule(string ruleName)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsEnableRule("taxes");
}
```

---

### 590

> **They ask:** How do I read how much time a timer has left?

**Vitruvius:** With `xsUnsyncGetTimerTimeRemaining`. It gives the rest. Keep the player at -1: for a single player the answers may differ between machines, and that breaks the game.

```xs
void main() {
    float left = xsUnsyncGetTimerTimeRemaining(1, cTimerUnitSeconds);
}
```

---

### 591

> **They ask:** Where do I put my .xs file so that the game finds it?

**Vitruvius:** In the game's own folder `AoE2DE\resources\_common\xs`, under any name that ends in `.xs`. To send a script to others in a lobby keep it in your profile or mods folder instead, for the game does not hand out files from its own folder.

---

### 592

> **They ask:** what does infiniteLoopLimit do

**Vitruvius:** Write `infiniteLoopLimit = 1000;` in the function. Every loop in it then stops after that many repeats, or exactly one more.

---

### 593

> **They ask:** Signature of `xsArraySetInt`, please.

**Vitruvius:** `bool xsArraySetInt(int arrayId, int index, int value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    xsArraySetInt(list, 2, 25);
}
```

---

### 594

> **They ask:** I want to call a function with an argument as soon as the script has loaded.

**Vitruvius:** With `xsAddRuntimeEvent`. It calls your function once the whole script has run and before the rules begin. The first text is `"Random Map"` in a map and `"Scenario Triggers"` in a scenario. Your function must take one int.

```xs
void greet(int player = 1) {
    xsChatData("Ave, player " + player);
}

void main() {
    xsAddRuntimeEvent("Random Map", "greet", 2);
}
```

---

### 595

> **They ask:** My percentage is always 0. I wrote kills / total * 100.

**Vitruvius:** In XS the first number decides what kind the result is. If it is an int, everything behind the point is lost, even when a float follows. Put the float first: `5.5 * 9`, or `100.0 * kills / total`. To begin with an int variable, multiply by 1.0 in front: `1.0 * kills / total`.

---

### 596

> **They ask:** xsRemoveTask arguments?

**Vitruvius:** `void xsRemoveTask(int objectOrClassId, int actionType, int targetObjectOrClassId, int playerId)`. It gives nothing back. `targetObjectOrClassId` and `playerId` may be left out. For example:

```xs
void main() {
    xsModifyObjectTasks(125, 1, -1);
}
```

---

### 597

> **They ask:** xsArraySetBool arguments?

**Vitruvius:** `bool xsArraySetBool(int arrayId, int index, bool value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArraySetBool(list, 2, true);
}
```

---

### 598

> **They ask:** Which victory belongs to the second game mode?

**Vitruvius:** With `xsGetVictoryConditionForSecondaryGameMode`. It answers with the same four constants as `xsGetVictoryCondition`.

```xs
void main() {
    int kind = xsGetVictoryConditionForSecondaryGameMode();
}
```

---

### 599

> **They ask:** I have five rules for the final battle. Can I start them all with one call?

**Vitruvius:** With `xsEnableRuleGroup`. Give each of them the line `group finale`, and this wakes the whole group.

```xs
void main() {
    xsEnableRuleGroup("finale");
}
```

---

### 600

> **They ask:** Signature of `xsWriteVector`, please.

**Vitruvius:** `bool xsWriteVector(vector data)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteVector(xsGetUnitPosition(101));
        xsCloseFile();
    }
}
```

---

### 601

> **They ask:** How do I write `for (int i = 7; i >= 0; i--)` in XS?

**Vitruvius:** `for (i = 7; >= 0)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 8 times.

---

### 602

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
>         int wolf = (int)(xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0)));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the casts. Casts such as `(int)` do not work. An assignment turns one kind into the other by itself. All the rest is as you wrote it.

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

### 603

> **They ask:** How do I read a file that my scenario saved earlier?

**Vitruvius:** With `xsOpenFile`. Give its name without `.xsdat`. Then read in the same order in which you wrote. Online every player needs the same file.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        int level = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 604

> **They ask:** What does `xsChatData` take and give back?

**Vitruvius:** `void xsChatData(string message, int value)`. It gives nothing back. `value` may be left out. For example:

```xs
void main() {
    int score = 42;
    xsChatData("Score: " + score);
    xsChatData("Score: %d", score);
}
```

---

### 605

> **They ask:** My chat shows 33.333332. How do I shorten it?

**Vitruvius:** With `round`. Give the number and how many places you want. Left alone it keeps two; the most is eight.

```xs
void main() {
    float share = 100.0 / 3;
    xsChatData("Each gets " + round(share, 1));
}
```

---

### 606

> **They ask:** How do I read one entry of an XS array of positions? list[2] is an error.

**Vitruvius:** With `xsArrayGetVector`. XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `vector(0, 0, 0)`.

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    vector third = xsArrayGetVector(list, 2);
}
```

---

### 607

> **They ask:** How do I round down?

**Vitruvius:** With `floor`. It gives the whole number below, still as a float.

```xs
void main() {
    float rows = floor(7.9);
}
```

---

### 608

> **They ask:** What gives me the third number of a vector?

**Vitruvius:** With `xsVectorGetZ`. This does. On a map the third number is the height.

```xs
void main() {
    vector spot = vector(12.5, 40.0, 2.0);
    float z = xsVectorGetZ(spot);
    xsChatData("z is " + z);
}
```

---

### 609

> **They ask:** why does this xs not load
>
> ```xs
> void main() {
>     int high = 0;
>     int width = xsGetMapWidth();
>     int height = xsGetMapHeight();
>     for (x = 0; < width) {
>         for (y = 0; < height) {
>             if (xsGetMapTileAttribute(x, y, cTileElevation) > 3) {
>                 high += 1;
>             }
>         }
>     }
>     float share = 100.0 * high / (width * height);
>     xsChatData("High tiles: " + high + ", that is " + round(share, 1) + " percent of the map.");
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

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

### 610

> **They ask:** Signature of `xsArrayCreateBool`, please.

**Vitruvius:** `int xsArrayCreateBool(int size, bool defaultValue, string uniqueName)`. It gives back an `int`. `defaultValue` and `uniqueName` may be left out. For example:

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
}
```

---

### 611

> **They ask:** How do I write `for (int i = 5; i >= 1; i--)` in XS?

**Vitruvius:** `for (i = 5; >= 1)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 5 times.

---

### 612

> **They ask:** What does `xsArrayGetSize` take and give back?

**Vitruvius:** `int xsArrayGetSize(int arrayId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int names = xsArrayCreateString(4, "nobody");
    xsChatData("There are %d places.", xsArrayGetSize(names));
}
```

---

### 613

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cLoom 22
>
> rule freeLoom
>     active
>     minInterval 10
> {
>     if (xsGetGameTime() < 300) {
>         return;
>     }
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (xsGetPlayerInGame(p) && (xsGetTechState(cLoom, p) != cTechStateDone)) {
>             xsResearchTechnology(cLoom, true, false, p);
>         }
>     }
>     xsDisableSelf();
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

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

### 614

> **They ask:** why does this xs not load
>
> ```xs
> int largest(int list) {
>     int best = xsArrayGetInt(list, 0);
>     for (i = 1; < xsArrayGetSize(list)) {
>         int value = xsArrayGetInt(list, i);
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

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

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

### 615

> **They ask:** What does `xsGetUnitBuildPoints` take and give back?

**Vitruvius:** `float xsGetUnitBuildPoints(int unitId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float points = xsGetUnitBuildPoints(350);
}
```

---

### 616

> **They ask:** No error, yet the result is cut off somewhere. Can you find it?
>
> ```xs
> void main() {
>     int high = 0;
>     int width = xsGetMapWidth();
>     int height = xsGetMapHeight();
>     for (x = 0; < width) {
>         for (y = 0; < height) {
>             if (xsGetMapTileAttribute(x, y, cTileElevation) > 3) {
>                 high = high + 1;
>             }
>         }
>     }
>     float share = 100 * high / (width * height);
>     xsChatData("High tiles: " + high + ", that is " + round(share, 1) + " percent of the map.");
> }
> ```

**Vitruvius:** This is a habit of other languages: whole numbers in a sum. The first number of a product decides its kind. `30 * i` with an int in front is cut to a whole number, and so is all that follows; `30.0 * i` is not. All the rest is as you wrote it.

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

### 617

> **They ask:** How do I take the message off the screen again?

**Vitruvius:** With `xsClearInstructions`. It clears the panel. `cPanelTop` is the one that is used when you name none.

```xs
void main() {
    xsClearInstructions(cPanelTop);
}
```

---

### 618

> **They ask:** How do I know whether a player has finished Loom?

**Vitruvius:** With `xsGetTechState`. Compare its answer with the `cTechState` constants: `cTechStateDone` is finished, `cTechStateResearching` is under way.

```xs
void main() {
    if (xsGetTechState(22, 1) == cTechStateDone) {
        xsChatData("The villagers wear leather.");
    }
}
```

---

### 619

> **They ask:** what does static do in xs

**Vitruvius:** Declare it inside the function as `static int count = 0;`. It gets its value only once and keeps what you give it from call to call.

---

### 620

> **They ask:** Is there a random function with only one argument?

**Vitruvius:** With `xsGetRandomNumberMax`. Yes. It starts at 0, and the upper end that you give never comes: 4 means 0, 1, 2 or 3.

```xs
void main() {
    int pick = xsGetRandomNumberMax(4);
}
```

---

### 621

> **They ask:** What is a villager carrying?

**Vitruvius:** With `xsGetUnitAttributeTypesHeld`. It gives an array with the resources that the unit holds. Only trade units ever hold more than one.

```xs
void main() {
    int kinds = xsGetUnitAttributeTypesHeld(101);
    if (xsArrayGetSize(kinds) > 0) {
        xsChatData("Resource number " + xsArrayGetInt(kinds, 0));
    }
}
```

---

### 622

> **They ask:** Spawn a circle of 12 wolves around the middle of the map in XS.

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

### 623

> **They ask:** xsResetNetData arguments?

**Vitruvius:** `void xsResetNetData()`. It gives nothing back. It takes nothing. For example:

```xs
void main() {
    xsResetNetData();
}
```

---

### 624

> **They ask:** Which arguments does xsArrayGetVector have in XS, and in what order?

**Vitruvius:** `vector xsArrayGetVector(int arrayId, int index)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    vector third = xsArrayGetVector(list, 2);
}
```

---

### 625

> **They ask:** Signature of `xsWriteNetInt`, please.

**Vitruvius:** `int xsWriteNetInt(int value)`. It gives back an `int`. Every argument must be given. For example:

```xs
void receive(int sender = 0) {
    xsSetReadNetDataPosition(0);
    int level = xsReadNetInt();
    xsChatData("Level " + level);
}

void main() {
    xsResetNetData();
    int at = xsWriteNetInt(3);
    xsSendNetData("receive");
}
```

---

### 626

> **They ask:** How do I send a signal to the AI from XS?

**Vitruvius:** With `xsSetAiSignal`. Name the signal and its value.

```xs
void main() {
    xsSetAiSignal(3, 1);
}
```

---

### 627

> **They ask:** vector(x, y, 0) gives an error when x and y are variables. What now?

**Vitruvius:** `vector(...)` accepts only plain numbers, no variables and no sums. Use `xsVectorSet(x, y, 0.0)`, which takes anything.

---

### 628

> **They ask:** What does `xsChatData("It is " + (250 / 1000));` show in XS?

**Vitruvius:** 0. The first number, 250, is an int, so each step is cut to a whole number. The true value is 0.25; for that, begin with a float: `250.0 / 1000` gives 0.250000.

---

### 629

> **They ask:** xsGetMapID arguments?

**Vitruvius:** `int xsGetMapID()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int type = xsGetMapID();
}
```

---

### 630

> **They ask:** Which arguments does xsGetTechState have in XS, and in what order?

**Vitruvius:** `int xsGetTechState(int techId, int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetTechState(22, 1) == cTechStateDone) {
        xsChatData("The villagers wear leather.");
    }
}
```

---

### 631

> **They ask:** primes in xs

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

### 632

> **They ask:** How do I write `for (int i = 10; i > 0; i--)` in XS?

**Vitruvius:** `for (i = 10; > 0)`. No type, the name only once, and no third part: XS finds the direction by itself. It runs 10 times.

---

### 633

> **They ask:** What does `xsSetTechName` take and give back?

**Vitruvius:** `void xsSetTechName(int techId, int playerId, string description)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetTechName(22, 1, "Leather Aprons");
}
```

---

### 634

> **They ask:** xsGetRandomNumberMax arguments?

**Vitruvius:** `int xsGetRandomNumberMax(int max)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int pick = xsGetRandomNumberMax(4);
}
```

---

### 635

> **They ask:** How do I read which terrain lies on a tile?

**Vitruvius:** With `xsGetMapTileAttribute`. It takes x, y and what you want to know: `cTileTerrainId` for the ground, `cTileElevation` for the height.

```xs
void main() {
    int ground = xsGetMapTileAttribute(40, 40, cTileTerrainId);
}
```

---

### 636

> **They ask:** could not parse the code for main... what is wrong here?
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
>         gold = gold + 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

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

### 637

> **They ask:** Which value has 100 * 1 / 2 in XS?

**Vitruvius:** 50. The first number, 100, is an int, so each step is cut to a whole number.

---

### 638

> **They ask:** find the closest unit to a position in XS

**Vitruvius:** It goes through all of them and keeps the one with the shortest way. If the player has none it gives -1, so test for that.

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

### 639

> **They ask:** Which arguments does xsIsRuleEnabled have in XS, and in what order?

**Vitruvius:** `bool xsIsRuleEnabled(string ruleName)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsIsRuleEnabled("taxes")) {
        xsChatData("The collectors are on the road.");
    }
}
```

---

### 640

> **They ask:** what does mutable mean in xs

**Vitruvius:** A function must stand above its first call. If you cannot arrange that, write it first as `mutable` with an empty body, then define it in full later with the same return type and the same parameters. The last body always wins, even for calls above it.

---

### 641

> **They ask:** How do I read the timer of the second game mode?

**Vitruvius:** With `xsGetVictoryTimeForSecondaryGameMode`. It works like `xsGetVictoryTime`: half seconds, and -1 when there is no timer.

```xs
void main() {
    int left = xsGetVictoryTimeForSecondaryGameMode();
}
```

---

### 642

> **They ask:** I need a simple sort in XS, no library.

**Vitruvius:** XS has no sort of its own. This one is the simplest: it goes through the array again and again and swaps neighbours that stand wrongly. For some dozens of numbers it is quick enough.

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

### 643

> **They ask:** xsDisableRule arguments?

**Vitruvius:** `void xsDisableRule(string ruleName)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsDisableRule("taxes");
}
```

---

### 644

> **They ask:** How do I get the name of the map in XS?

**Vitruvius:** With `xsGetMapName`. It gives the name. With true the ending of the file comes too, so you can tell a random map from a scenario.

```xs
void main() {
    string map = xsGetMapName(true);
    xsChatData("We fight on " + map);
}
```

---

### 645

> **They ask:** Can I save a position in one go?

**Vitruvius:** With `xsWriteVector`. Yes, it writes the three numbers one after another, 12 bytes in all.

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteVector(xsGetUnitPosition(101));
        xsCloseFile();
    }
}
```

---

### 646

> **They ask:** How do I read how many hitpoints the knights of a player have?

**Vitruvius:** With `xsGetObjectAttribute`. It reads the kind, with all upgrades of that player. For one wounded knight there is `xsGetUnitHitpoints`.

```xs
void main() {
    float health = xsGetObjectAttribute(1, 38, cHitpoints);
    xsChatData("A knight has " + health);
}
```

---

### 647

> **They ask:** floor arguments?

**Vitruvius:** `float floor(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float rows = floor(7.9);
}
```

---

### 648

> **They ask:** max of an array in xs?

**Vitruvius:** It takes the array's number, begins with the first value and keeps whatever is greater.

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

### 649

> **They ask:** What does `xsArrayResizeFloat` take and give back?

**Vitruvius:** `bool xsArrayResizeFloat(int arrayId, int newSize)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    xsArrayResizeFloat(list, 16);
}
```

---

### 650

> **They ask:** Signature of `xsSetTechDescription`, please.

**Vitruvius:** `void xsSetTechDescription(int techId, int playerId, string description)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetTechDescription(22, 1, "Your villagers no longer fear the wolf.");
}
```

---

### 651

> **They ask:** How do I tell whether the running timer is for a wonder or for relics?

**Vitruvius:** With `xsGetVictoryCondition`. It gives `cWonderVictory`, `cRelicVictory`, `cKingOfTheHillVictory` or `cStandardVictory`.

```xs
void main() {
    if (xsGetVictoryCondition() == cWonderVictory) {
        xsChatData("Somebody is building for eternity.");
    }
}
```

---

### 652

> **They ask:** Why does my multiplayer game go out of sync when I use xsUnsyncGetLocalPlayerId?

**Vitruvius:** Such a function gives another answer on each computer. If it decides anything that happens in the game, the computers no longer agree and the match breaks. Use it for texts and pictures only, or share the value first with `xsSendNetData`.

---

### 653

> **They ask:** How do I keep a player from deleting a building?

**Vitruvius:** With `xsSetUnitProperty`. Set its property `cUnitDeletable` to 0.

```xs
void main() {
    xsSetUnitProperty(350, cUnitDeletable, 0.0);
}
```

---

### 654

> **They ask:** I divide villagers into groups of 5 and need enough groups for all. How do I round up to an int?

**Vitruvius:** With `xsCeilToInt`. It rounds up to the next whole number and gives an int. Begin the division with a float, or the fraction is lost before it can be rounded.

```xs
void main() {
    float villagers = 23.0;
    int groups = xsCeilToInt(villagers / 5);
    xsChatData("Groups: " + groups);
}
```

---

### 655

> **They ask:** Let a wave of raiders attack player 1 every three minutes, and let each wave be one rider larger. XS for a scenario.

**Vitruvius:** Each wave gets one more rider than the last. They appear in the corner, and those that found a place are sent off together. Change the corner and the target to your own tiles.

```xs
const int cRider = 448;
int wave = 0;
int riders = -1;

rule raid
    active
    minInterval 180
{
    wave = wave + 1;
    int placed = 0;
    if (riders == -1) {
        riders = xsArrayCreateInt(1, -1);
    }
    xsArrayResizeInt(riders, wave + 2);
    for (i = 0; < wave + 2) {
        int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
        if (rider != -1) {
            xsArraySetInt(riders, placed, rider);
            placed = placed + 1;
        }
    }
    if (placed > 0) {
        xsArrayResizeInt(riders, placed);
        xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
        xsChatData("Wave %d is riding!", wave);
    }
}
```

---

### 656

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsGetPlayerInGame(p) == false) {
>             continue;
>         }
>         double food = xsPlayerAttribute(p, cAttributeFood);
>         food = food + 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the types. There is no `double`; the kind is called `float`. All the rest is as you wrote it.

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

### 657

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (int i = 0; i < 12; i++) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData("Wolves without a place: " + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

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

### 658

> **They ask:** How do I change the text under a technology?

**Vitruvius:** With `xsSetTechDescription`. It sets the description for one player.

```xs
void main() {
    xsSetTechDescription(22, 1, "Your villagers no longer fear the wolf.");
}
```

---

### 659

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> #define cRider 448
> int wave = 0;
> int riders = -1;
>
> rule raid
>     active
>     minInterval 180
> {
>     wave = wave + 1;
>     int placed = 0;
>     if (riders == -1) {
>         riders = xsArrayCreateInt(1, -1);
>     }
>     xsArrayResizeInt(riders, wave + 2);
>     for (i = 0; < wave + 2) {
>         int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
>         if (rider != -1) {
>             xsArraySetInt(riders, placed, rider);
>             placed = placed + 1;
>         }
>     }
>     if (placed > 0) {
>         xsArrayResizeInt(riders, placed);
>         xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
>         xsChatData("Wave %d is riding!", wave);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the constants. XS has no `#define`. A constant is written `const int cKnight = 38;`. All the rest is as you wrote it.

```xs
const int cRider = 448;
int wave = 0;
int riders = -1;

rule raid
    active
    minInterval 180
{
    wave = wave + 1;
    int placed = 0;
    if (riders == -1) {
        riders = xsArrayCreateInt(1, -1);
    }
    xsArrayResizeInt(riders, wave + 2);
    for (i = 0; < wave + 2) {
        int rider = xsCreateUnit(cRider, 2, xsVectorSet(5.0 + i, 5.0, 0.0));
        if (rider != -1) {
            xsArraySetInt(riders, placed, rider);
            placed = placed + 1;
        }
    }
    if (placed > 0) {
        xsArrayResizeInt(riders, placed);
        xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
        xsChatData("Wave %d is riding!", wave);
    }
}
```

---

### 660

> **They ask:** Which arguments does xsSetChatToPlayer have in XS, and in what order?

**Vitruvius:** `void xsSetChatToPlayer(int targetPlayer, bool enabled)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetChatToPlayer(2, false);
}
```

---

### 661

> **They ask:** What does `xsGetUnitClass` take and give back?

**Vitruvius:** `int xsGetUnitClass(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetUnitClass(101) == cCavalryClass) {
        xsChatData("It rides.");
    }
}
```

---

### 662

> **They ask:** How do I make a letter from its code?

**Vitruvius:** With `chr`. It is the way back from `ord`.

```xs
void main() {
    string letter = chr(65);
}
```

---

### 663

> **They ask:** Does XS have double, char or long?

**Vitruvius:** Five: `int`, `float`, `bool`, `string` and `vector`. There is no `double`, `char` or `long`. Take `float` for the first, and `string` or `int` for the others.

---

### 664

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> #define cEnd 600
>
> rule countdown
>     active
>     minInterval 1
> {
>     int left = cEnd - xsGetGameTime();
>     if (left == 300) {
>         xsChatData("Five minutes remain.");
>     }
>     if (left == 60) {
>         xsChatData("Only one minute remains!");
>     }
>     if (left <= 0) {
>         xsChatData("The hour has struck.");
>         xsDisableSelf();
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the constants. XS has no `#define`. A constant is written `const int cKnight = 38;`. All the rest is as you wrote it.

```xs
const int cEnd = 600;

rule countdown
    active
    minInterval 1
{
    int left = cEnd - xsGetGameTime();
    if (left == 300) {
        xsChatData("Five minutes remain.");
    }
    if (left == 60) {
        xsChatData("Only one minute remains!");
    }
    if (left <= 0) {
        xsChatData("The hour has struck.");
        xsDisableSelf();
    }
}
```

---

### 665

> **They ask:** Signature of `xsGetColorMood`, please.

**Vitruvius:** `int xsGetColorMood()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsGetColorMood() == cColorMoodNight) {
        xsChatData("Light the torches.");
    }
}
```

---

### 666

> **They ask:** Can I have a global string in XS?

**Vitruvius:** A text given to a global variable at its declaration is lost. Declare it as `string title = "";` and set it inside `main()`. Or write a small function that returns the text.

---

### 667

> **They ask:** xsSetDiplomacy arguments?

**Vitruvius:** `bool xsSetDiplomacy(int sourcePlayerId, int targetPlayerId, int diploStance, bool mirror)`. It gives back a `bool`. `mirror` may be left out. For example:

```xs
void main() {
    xsSetDiplomacy(1, 2, cDiplomacyEnemy, true);
}
```

---

### 668

> **They ask:** How do I see whether the map is an .rms file?

**Vitruvius:** With `strEndsWith`. Take its name with the ending and test the end.

```xs
void main() {
    if (strEndsWith(xsGetMapName(true), ".rms")) {
        xsChatData("A random map.");
    }
}
```

---

### 669

> **They ask:** Can I write (int)x in XS?

**Vitruvius:** No. Casts in brackets do not work in XS and can quietly give 0. Assign the value to a variable of the kind you want: `float f = count;`.

---

### 670

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> rule goldenFleece
>     active
>     minInterval 5
> {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
>             xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
>             xsDisableSelf();
>             break;
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
rule goldenFleece
    active
    minInterval 5
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
            xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
            xsDisableSelf();
            break;
        }
    }
}
```

---

### 671

> **They ask:** Which arguments does xsGetStrategicNumber have in XS, and in what order?

**Vitruvius:** `int xsGetStrategicNumber(int id)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int percent = xsGetStrategicNumber(117);
}
```

---

### 672

> **They ask:** Write an XS rule that announces the first player to reach 2000 gold and then stops.

**Vitruvius:** It looks every five seconds. When it has found someone it speaks once and puts itself to sleep.

```xs
rule goldenFleece
    active
    minInterval 5
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
            xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
            xsDisableSelf();
            break;
        }
    }
}
```

---

### 673

> **They ask:** My message "1 minute left" shows up without the 1.

**Vitruvius:** The chat swallows a 0 or 1 at the very beginning. Begin with a word: "Only 1 minute left".

---

### 674

> **They ask:** How do I read the charge of a Coustillier?

**Vitruvius:** With `xsGetUnitCharge`. It gives the charge of one unit at this moment.

```xs
void main() {
    float charge = xsGetUnitCharge(101);
}
```

---

### 675

> **They ask:** what is cActivationTime

**Vitruvius:** Inside the body of a rule, `cActivationTime` holds the second in which it was activated. So `xsGetGameTime() - cActivationTime` is its age.

---

### 676

> **They ask:** Can I call the Franks "Gauls" in my scenario?

**Vitruvius:** With `xsSetPlayerCivName`. You can give a player's civilization another name. Its bonuses stay as they are.

```xs
void main() {
    xsSetPlayerCivName(1, "Gauls");
}
```

---

### 677

> **They ask:** How do I make two players enemies in the middle of the game?

**Vitruvius:** With `xsSetDiplomacy`. Set the stance of the first towards the second. With true at the end the second answers in kind.

```xs
void main() {
    xsSetDiplomacy(1, 2, cDiplomacyEnemy, true);
}
```

---

### 678

> **They ask:** Some IDs belong only to Gaia. How do I check before I use one?

**Vitruvius:** With `xsIsObjectValid`. It tells whether the object exists for that player.

```xs
void main() {
    if (xsIsObjectValid(594, 1)) {
        xsChatData("Player 1 knows sheep.");
    }
}
```

---

### 679

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> bool isPrime(int number) {
>     if (number < 2) {
>         return (false);
>     }
>     int d = 2;
>     while (d * d <= number) {
>         if (number % d == 0) {
>             return (false);
>         }
>         d = d + 1;
>     }
>     return (true);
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

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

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

### 680

> **They ask:** How do I change the description of a unit type?

**Vitruvius:** With `xsSetObjectDescription`. Player, object, text.

```xs
void main() {
    xsSetObjectDescription(1, 38, "A rider who has seen too many winters.");
}
```

---

### 681

> **They ask:** Is there one function for the many small properties of a unit?

**Vitruvius:** With `xsGetUnitProperty`. Yes. The property is a constant that begins with `cUnit`, such as `cUnitDeletable` or `cUnitLocked`.

```xs
void main() {
    float locked = xsGetUnitProperty(350, cUnitLocked);
}
```

---

### 682

> **They ask:** In XS, what is the result of `1 / 2 * 100`?

**Vitruvius:** 0. The first number, 1, is an int, so each step is cut to a whole number. The true value is 50; for that, begin with a float: `1.0 / 2 * 100` gives 50.000000.

---

### 683

> **They ask:** Signature of `xsGetTime`, please.

**Vitruvius:** `int xsGetTime()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int late = xsGetTime();
}
```

---

### 684

> **They ask:** Signature of `strTrimStart`, please.

**Vitruvius:** `string strTrimStart(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string clean = strTrimStart("  Roma");
}
```

---

### 685

> **They ask:** Can a rule change its own maxInterval while it runs?

**Vitruvius:** With `xsSetRuleMaxIntervalSelf`. Yes, from inside its own body.

```xs
rule sentry
    active
    minInterval 30
{
    xsSetRuleMaxIntervalSelf(40);
}
```

---

### 686

> **They ask:** Which arguments does xsGetVictoryCondition have in XS, and in what order?

**Vitruvius:** `int xsGetVictoryCondition()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsGetVictoryCondition() == cWonderVictory) {
        xsChatData("Somebody is building for eternity.");
    }
}
```

---

### 687

> **They ask:** xsSetZoom arguments?

**Vitruvius:** `bool xsSetZoom(int playerId, float zoom, float duration)`. It gives back a `bool`. `duration` may be left out. For example:

```xs
void main() {
    xsSetZoom(1, 1.25, 3.0);
}
```

---

### 688

> **They ask:** What does `xsChatData("It is " + (250.0 / 1000));` show in XS?

**Vitruvius:** 0.250000. The first number, 250.0, is a float, and so is the result.

---

### 689

> **They ask:** What does `xsGetAiSignal` take and give back?

**Vitruvius:** `int xsGetAiSignal(int signalId, bool useLegacyAi)`. It gives back an `int`. `useLegacyAi` may be left out. For example:

```xs
void main() {
    int signal = xsGetAiSignal(3);
}
```

---

### 690

> **They ask:** What does `xsChatData("It is " + (1.2 * 6));` show in XS?

**Vitruvius:** 7.200000. The first number, 1.2, is a float, and so is the result.

---

### 691

> **They ask:** Can I put braces around a few lines to keep a variable local?

**Vitruvius:** No. Braces belong only to functions, rules, `if`, loops and `switch`. On their own they are an error.

---

### 692

> **They ask:** What is the copy ID of a unit?

**Vitruvius:** With `xsGetUnitCopyId`. Some kinds are copies of another in the game's data. This tells, for one unit on the map, which one it was copied from.

```xs
void main() {
    int copy = xsGetUnitCopyId(101);
}
```

---

### 693

> **They ask:** King of a hill in XS: whoever has the most units within 8 tiles of the middle gets 10 gold every 5 seconds.

**Vitruvius:** It measures how far every cavalry and infantry unit stands from the middle and counts those within 8 tiles. A tie pays nobody. One array is used again each time, for arrays never go away.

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

### 694

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int largest(int list = -1) {
>     int best = xsArrayGetInt(list, 0);
>     for (i = 1; < xsArrayGetSize(list)) {
>         int value = xsArrayGetInt(list, i);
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

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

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

### 695

> **They ask:** Which number do I give xsEffectAmount to set melee armor to 2?

**Vitruvius:** 1026: the class times 256 plus the value, 4 × 256 + 2. In the script it reads better as `cDamageClassMelee * 256 + 2`, with the attribute `cArmor`.

---

### 696

> **They ask:** What will I see when this script runs?
>
> ```xs
> void knock() {
>     int count = 0;
>     count = count + 1;
>     xsChatData("Count " + count);
> }
>
> void main() {
>     knock();
>     knock();
>     knock();
> }
> ```

**Vitruvius:** "Count 1", and only once on the screen. The variable is made anew at each call, so the three messages are the same, and the chat leaves out a message that repeats the one before.

---

### 697

> **They ask:** How do I read where a building sends its soldiers?

**Vitruvius:** With `xsGetUnitGatherPoint`. It gives a vector. If the point was set on an object, the z holds that object's number, and x and y mean nothing.

```xs
void main() {
    vector flag = xsGetUnitGatherPoint(350);
}
```

---

### 698

> **They ask:** How do I read a sent position?

**Vitruvius:** With `xsReadNetVector`. It reads the next value as a vector.

```xs
void receive(int sender = 0) {
    vector spot = xsReadNetVector();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 699

> **They ask:** How do I know whether any villager of a player is building?

**Vitruvius:** With `xsObjectHasAction`. It answers true if at least one such unit does that action. More filters may follow: against whom, and on what.

```xs
void main() {
    if (xsObjectHasAction(1, cVillagerClass, cUnitActionBuild)) {
        xsChatData("The masons are at work.");
    }
}
```

---

### 700

> **They ask:** What does `hex` take and give back?

**Vitruvius:** `int hex(string str, int defaultValue)`. It gives back an `int`. `defaultValue` may be left out. For example:

```xs
void main() {
    int colour = hex("FF", 0);
}
```

---

### 701

> **They ask:** How do I read a text that was sent?

**Vitruvius:** With `xsReadNetString`. Inside the function that `xsSendNetData` calls. Read in the order of the writing.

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

### 702

> **They ask:** Is there a sort function for arrays in XS?

**Vitruvius:** None is built in. You can write a simple one with two loops, or use the library `aoe2_xsSort`.

---

[Next page](xs_guide_v1_06.md)
