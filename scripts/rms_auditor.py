#!/usr/bin/env python3
"""Balance and fairness auditor for Definitive Edition random map scripts.

Builds on scripts/check_rms.py. Reports structural problems first, then
common balance pitfalls that the structural check cannot see.

Usage: python3 scripts/rms_auditor.py FILE.rms [...]
Never modifies a file. A clean report does not prove the map is fair;
only many games can show that.
"""
import sys
from pathlib import Path

# Reuse the existing structural checker
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_rms import check as structural_check, tokenise

ROOT = Path(__file__).resolve().parent.parent


def audit(text):
    findings = []
    say = lambda level, line, msg: findings.append((level, line, msg))

    # Structural first
    for level, line, msg in structural_check(text):
        findings.append((level, line, msg))

    toks, _ = tokenise(text)
    if not toks:
        return findings

    # Simple scans for common balance issues
    text_lower = text.lower()
    lines = text.splitlines()

    # Missing set_gaia_object_only on objects that should be Gaia
    if "create_object" in text_lower and "set_gaia_object_only" not in text_lower:
        # Heuristic: if there are gold/stone/deer etc. without the flag
        for i, line in enumerate(lines, 1):
            low = line.lower()
            if any(obj in low for obj in ("gold", "stone", "deer", "boar", "sheep", "relic")) and "create_object" in low:
                if "set_gaia_object_only" not in text_lower[max(0, text_lower.find(low)-200):text_lower.find(low)+200]:
                    say("balance", i, "object that is usually Gaia may be missing set_gaia_object_only")

    # Inconsistent or missing min_distance_to_players
    has_min_dist = "min_distance_to_players" in text_lower
    if "create_object" in text_lower and not has_min_dist:
        say("balance", 1, "no min_distance_to_players found; resources may spawn too close to towns")

    # Blocked spawns heuristic: avoid_forest_zone missing when forests are present
    if "create_terrain" in text_lower and "forest" in text_lower and "avoid_forest_zone" not in text_lower:
        say("balance", 1, "forests present but no avoid_forest_zone; villagers may be trapped")

    # Very tight resource clusters
    if "set_tight_grouping" in text_lower and "number_of_groups" in text_lower:
        say("info", 1, "tight grouping used; confirm groups are not so tight they block building")

    return findings


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    bad = 0
    for p in sys.argv[1:]:
        path = Path(p)
        if not path.exists():
            print(f"{p}: file not found")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        findings = audit(text)
        bad += bool(findings)
        print(f"{p}: {len(findings)} finding(s)")
        for level, line, msg in findings[:30]:
            print(f"  line {line}: [{level}] {msg}")
        if len(findings) > 30:
            print(f"  ... and {len(findings) - 30} more")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
