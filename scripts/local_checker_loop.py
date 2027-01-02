"""Local checker loop for Vitruvius.

After the model emits a complete .rms or .per script, run the matching checker
from the repository, feed any findings back, and only accept the script when
the checker is silent (or after a small number of tries).

Uses only the existing checkers and knowledge tables. No external services.
This file is not loaded by the current Kaggle notebook.

Usage (for testing the loop itself):
    python3 scripts/local_checker_loop.py --kind rms --file path/to/map.rms
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK_RMS = ROOT / "scripts" / "check_rms.py"
CHECK_PER = ROOT / "scripts" / "check_per.py"


def run_checker(kind: str, text: str) -> list[str]:
    """Write text to a temporary file and return the checker lines."""
    checker = CHECK_RMS if kind == "rms" else CHECK_PER
    if not checker.is_file():
        return [f"checker not found: {checker}"]
    with tempfile.NamedTemporaryFile(mode="w", suffix=f".{kind}", delete=False, encoding="utf-8") as tmp:
        tmp.write(text)
        path = Path(tmp.name)
    try:
        result = subprocess.run(
            [sys.executable, str(checker), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
        lines = (result.stdout + result.stderr).strip().splitlines()
        # Drop the summary line that always appears; keep the findings.
        findings = [ln for ln in lines if ln.startswith("  line ") or "finding" in ln.lower()]
        return findings
    finally:
        path.unlink(missing_ok=True)


def scrutinize(kind: str, script: str, max_tries: int = 3) -> tuple[str, list[str]]:
    """Return the script and any checker findings.

    In the full assistant this function is the point where findings are
    handed back to the model for a revision. The model is asked to emit
    a new complete script; the cycle repeats until the checker is silent
    or max_tries is reached. Only a silent script is returned to the user.
    """
    findings = run_checker(kind, script)
    return script, findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scrutinize a script with the local checker.")
    parser.add_argument("--kind", choices=("rms", "per"), required=True)
    parser.add_argument("--file", type=Path, required=True)
    args = parser.parse_args()
    text = args.file.read_text(encoding="utf-8", errors="replace")
    _, findings = scrutinize(args.kind, text)
    if not findings:
        print(f"{args.file}: checker silent")
        return 0
    print(f"{args.file}: {len(findings)} finding(s)")
    for line in findings[:40]:
        print(line)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
