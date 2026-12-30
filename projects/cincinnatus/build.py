"""Check the files of Cincinnatus against each other, then pack them as a mod.

Run:  python build.py          (nothing to install)
Makes out/Cincinnatus/ (copy it into your local mods) and out/Cincinnatus.zip (for the mods website).
"""
import json, re, shutil, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME, SOURCE, OUT = "Cincinnatus", HERE / "source", HERE / "out"

STRING_OR_COMMENT = re.compile(r'"[^"\n]*"|;[^\n]*')


def code(path):
    """The file without its comments and chat lines, so that only the rules are left."""
    return STRING_OR_COMMENT.sub(lambda m: '""' if m[0][0] == '"' else "", path.read_text(encoding="utf-8"))


def files_in_order():
    """The first file, then every file it loads, in the order the game reads them."""
    first = SOURCE / f"{NAME}.per"
    uncommented = re.sub(r";[^\n]*", "", first.read_text(encoding="utf-8"))
    return [first] + [SOURCE / f"{part}.per" for part in re.findall(r'\(load "([^"]+)"\)', uncommented)]


def check():
    """The game gives little help when an AI is broken, so look for the usual slips here."""
    faults, known, files = [], set(), files_in_order()
    for path in files:
        if not path.exists():
            faults.append(f"{path.name} is loaded but does not exist")
            continue
        text = code(path)
        if text.count("(") != text.count(")"):
            faults.append(f"{path.name}: the brackets do not match")
        if text.count("(defrule") != text.count("=>"):
            faults.append(f"{path.name}: a rule has no => between its questions and its orders")
        for name, value in re.findall(r"\(defconst\s+(\S+)\s+([^)]+)\)", text):
            if name in known: faults.append(f"{path.name}: {name} is defined twice")
            known.add(name)
        for name in re.findall(r"\b((?:gl|t|state|hands)-[a-z-]+)\b", text):
            if name not in known: faults.append(f"{path.name}: {name} is used before it is defined")
        for rule in re.split(r"\(defrule", text)[1:]:
            shares = re.findall(r"sn-(?:food|wood|gold|stone)-gatherer-percentage\s+(\d+)", rule)
            if shares and sum(map(int, shares)) != 100:
                faults.append(f"{path.name}: gatherers add up to {sum(map(int, shares))}, not 100")
    for path in sorted((SOURCE / NAME).glob("*.per")):
        if path not in files: faults.append(f"{path.name} is never loaded")
    return faults


def main():
    faults = check()
    if faults: sys.exit("Not built:\n  " + "\n  ".join(faults))
    mod = OUT / NAME
    if mod.exists(): shutil.rmtree(mod)
    ai = mod / "resources/_common/ai"
    ai.mkdir(parents=True)
    # The empty .ai file puts the name in the game's list. The .per beside it holds the rules.
    (ai / f"{NAME}.ai").write_text("")
    shutil.copy(SOURCE / f"{NAME}.per", ai)
    shutil.copytree(SOURCE / NAME, ai / NAME)
    info = {"Author": "Vitruvius", "CacheStatus": 0, "Title": NAME,
            "Description": "A computer opponent who farms in peace and fights only when struck."}
    (mod / "info.json").write_text(json.dumps(info), encoding="utf-8")
    # In the zip, the folders must sit at the top, not inside a folder with the mod's name.
    with zipfile.ZipFile(OUT / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in mod.rglob("*") if p.is_file()):
            z.writestr(zipfile.ZipInfo(f.relative_to(mod).as_posix(), (2000, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
    print("Built", NAME, "from", len(files_in_order()), "rule files")


if __name__ == "__main__":
    main()
