// Vesuvius: the warning, the eruption and the burning ash.
// The map script loads this file with #includeXS. build.py fills in the reach of the ash.

const int ASH_REACH = @ASH_REACH@;         // tiles from the middle of the crater
const int FIRST_ERUPTION = 600;       // game seconds
const int SHORTEST_REST = 420;        // from the end of one eruption to the start of the next
const int LONGEST_REST = 660;
const int WARNING = 45;
const int LASTS = 60;
const int BURN_EVERY = 5;             // seconds
const float BURN = 8.0;               // hit points each time
const float SPARED = 1.0;             // the ash never takes the last hit point

const int QUIET = 0;
const int MUTTERING = 1;
const int ERUPTING = 2;

int mountain = QUIET;
int nextEruption = FIRST_ERUPTION;
int nextBurn = 0;
int unitList = -1;                    // used again and again: a new list each time would eat memory
int kinds = -1;
int kindCount = 0;

void addKind(int unitClass = -1) {
    xsArraySetInt(kinds, kindCount, unitClass);
    kindCount = kindCount + 1;
}

// Everyone who walks: workers, soldiers, monks and engines. Buildings, sheep and the wild are left alone.
void setUp() {
    unitList = xsArrayCreateInt(1, -1, "vesuviusUnits");
    kinds = xsArrayCreateInt(13, -1, "vesuviusKinds");
    addKind(cVillagerClass);
    addKind(cInfantryClass);
    addKind(cArcherClass);
    addKind(cCavalryClass);
    addKind(cScoutCavalryClass);
    addKind(cCavalryArcherClass);
    addKind(cElephantArcherClass);
    addKind(cConquistadorClass);
    addKind(cHandCannoneerClass);
    addKind(cMonkClass);
    addKind(cMonkWithRelicClass);
    addKind(cSiegeWeaponClass);
    addKind(cScorpionClass);
}

void burn(int unit = -1) {
    vector place = xsGetUnitPosition(unit);
    float middle = xsGetMapWidth();       // made a decimal first: in XS a whole number divided by 2.0 stays whole
    middle = middle / 2.0;
    float dx = xsVectorGetX(place) - middle;
    float dy = xsVectorGetY(place) - middle;
    // The mountain is square, so the ash falls in a square.
    if (dx <= ASH_REACH && dx >= 0.0 - ASH_REACH && dy <= ASH_REACH && dy >= 0.0 - ASH_REACH) {
        float health = xsGetUnitHitpoints(unit);
        if (health > SPARED) {
            health = health - BURN;
            if (health < SPARED) {
                health = SPARED;
            }
            xsSetUnitHitpoints(unit, health);
        }
    }
}

void burnEveryone() {
    int player = 1;
    while (player <= 8) {
        if (xsGetPlayerInGame(player)) {
            int kind = 0;
            while (kind < kindCount) {
                // Wipe the list first: a search may leave old numbers at its end, and then a man would burn twice.
                int i = 0;
                int size = xsArrayGetSize(unitList);
                while (i < size) {
                    xsArraySetInt(unitList, i, -1);
                    i = i + 1;
                }
                unitList = xsGetPlayerUnitIds(player, xsArrayGetInt(kinds, kind), unitList);
                size = xsArrayGetSize(unitList);
                i = 0;
                while (i < size) {
                    int unit = xsArrayGetInt(unitList, i);
                    if (unit >= 0) {
                        burn(unit);
                    }
                    i = i + 1;
                }
                kind = kind + 1;
            }
        }
        player = player + 1;
    }
}

rule vesuviusWakes
    active
    minInterval 1
    maxInterval 1
{
    if (kinds < 0) {
        setUp();
    }
    int now = xsGetGameTime();
    if (mountain == QUIET && now >= nextEruption - WARNING) {
        mountain = MUTTERING;
        xsChatData("Vesuvius mutters. You have %d seconds to come down!", nextEruption - now);
    }
    if (mountain == MUTTERING && now >= nextEruption) {
        mountain = ERUPTING;
        nextBurn = now;
        xsChatData("Vesuvius erupts! The ash falls for %d seconds.", LASTS);
    }
    if (mountain == ERUPTING) {
        if (now >= nextEruption + LASTS) {
            mountain = QUIET;
            nextEruption = now + xsGetRandomNumberLH(SHORTEST_REST, LONGEST_REST + 1);
            xsChatData("The mountain sleeps. Its gold is waiting.");
        } else if (now >= nextBurn) {
            burnEveryone();
            nextBurn = now + BURN_EVERY;
        }
    }
}
