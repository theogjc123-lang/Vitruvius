// The Rubicon, for the map: tells everyone who has crossed, and pays the legion once.
// The map script loads this file with #includeXS.

include "river.xs";

const int LEGION_PAY = 300;      // gold for a player's first crossing

int crossedBefore = -1;
int nextPlayer = 1;              // one player is examined each second, to keep the game smooth

rule rubiconWatch
    active
    minInterval 1
    maxInterval 1
{
    if (riverReady == false) {
        setUpRiver();
        crossedBefore = xsArrayCreateInt(9, 0, "rubiconCrossed");
        xsChatData("This is the Rubicon. Whoever leads %d soldiers across it, begins a war.", LEGION);
    }
    if (xsGetPlayerInGame(nextPlayer)) {
        if (xsArrayGetInt(crossedBefore, nextPlayer) == 0) {
            if (hasCrossed(nextPlayer)) {
                xsArraySetInt(crossedBefore, nextPlayer, 1);
                xsSetPlayerAttribute(nextPlayer, cAttributeGold, xsPlayerAttribute(nextPlayer, cAttributeGold) + LEGION_PAY);
                xsChatData("Alea iacta est! Player %d has crossed the Rubicon.", nextPlayer);
            }
        }
    }
    nextPlayer = nextPlayer + 1;
    if (nextPlayer > 8) {
        nextPlayer = 1;
    }
}
