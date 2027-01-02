// The ears of the Senate: the computer opponent loads this file with (include "senate.xs").
// Every AI runs its scripts apart from the map, so it cannot read the variables of rubicon.xs. It looks for itself.
// This file only looks and never changes the game: an AI's script runs on the host's computer alone.

include "river.xs";

const int GOAL_CROSSER = @GOAL_CROSSER@;    // gl-crosser in Senatus.per

int asked = 0;

// The AI calls this by name, so it has no parameters. It looks at one player each time, and writes
// the number of that player into the goal if an army of theirs is across, or else 0.
bool askTheRiver() {
    if (riverReady == false) {
        setUpRiver();
    }
    asked = asked + 1;
    if (asked > 8) {
        asked = 1;
    }
    int answer = 0;
    if (xsGetPlayerInGame(asked)) {
        if (hasCrossed(asked)) {
            answer = asked;
        }
    }
    xsSetGoal(GOAL_CROSSER, answer);
    return (true);
}
