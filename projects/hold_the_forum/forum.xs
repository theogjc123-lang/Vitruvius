// Hold the Forum: scoring and wave timing.
// build.py puts this text inside the scenario, so players install one file only.
//
// The triggers and this script talk through scenario variables, and nothing else.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_ROMANS_IN = 0;      // 1 while a Roman soldier stands in the Forum
const int VAR_GOTHS_IN = 1;       // 1 while a Gothic soldier stands in the Forum
const int VAR_ROMAN_SCORE = 2;
const int VAR_GOTH_SCORE = 3;
const int VAR_SEND_WAVE = 4;      // set to 1 here, set back to 0 by the wave trigger

const int FIRST_WAVE_DELAY = 45;  // game seconds
const int LONGEST_GAP = 60;
const int SHORTEST_GAP = 25;
const int GAP_STEP = 5;           // each wave comes this much sooner than the last

int secondsToWave = FIRST_WAVE_DELAY;
int waveGap = LONGEST_GAP;

// One point a second to whoever holds the Forum alone. Contested or empty: nobody scores.
void scoreForum() {
    int romans = xsTriggerVariable(VAR_ROMANS_IN);
    int goths = xsTriggerVariable(VAR_GOTHS_IN);
    if (romans == 1 && goths == 0) {
        xsSetTriggerVariable(VAR_ROMAN_SCORE, xsTriggerVariable(VAR_ROMAN_SCORE) + 1);
    }
    if (goths == 1 && romans == 0) {
        xsSetTriggerVariable(VAR_GOTH_SCORE, xsTriggerVariable(VAR_GOTH_SCORE) + 1);
    }
}

void countDownToWave() {
    secondsToWave = secondsToWave - 1;
    if (secondsToWave <= 0) {
        xsSetTriggerVariable(VAR_SEND_WAVE, 1);
        secondsToWave = waveGap;
        waveGap = waveGap - GAP_STEP;
        if (waveGap < SHORTEST_GAP) {
            waveGap = SHORTEST_GAP;
        }
    }
}

// Called once every game second by the "Tick" trigger.
void forumTick() {
    scoreForum();
    countDownToWave();
}
