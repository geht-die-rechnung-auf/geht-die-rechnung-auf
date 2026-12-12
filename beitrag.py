#!/usr/bin/env python3
"""Prüft einen fremden Vorschlag, ohne etwas daraus auszuführen.

  python3 -I beitrag.py 12              Pull Request 12 holen und prüfen
  python3 -I beitrag.py 12 --quellen    dazu die Quellen laden (besser auf GitHub als auf dem eigenen Rechner)

Aus dem Vorschlag kommen nur die Tabellen parteien/<partei>/<name>.csv. Der Code stammt immer aus main.
Alles andere listet das Skript auf. Das liest ein Mensch als Text, erst dann wird es übernommen.
Rückgabe 0: nur Tabellen, und der Prüfer ist zufrieden. Rückgabe 2: sonst."""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent
TABELLE = re.compile(r"parteien/[a-z0-9-]+/[a-z_]+\.csv")
MAX_BYTES = 2_000_000


def git(*a, ordner=WURZEL):
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *a], cwd=ordner, check=True, capture_output=True).stdout


def teile(stand, basis):
    """Trennt den Vorschlag in Tabellen und alles andere."""
    start = git("merge-base", basis, stand).decode().strip()
    tabellen, rest = [], []
    for name in filter(None, git("diff", "--name-only", "--no-renames", "-z", start, stand).decode("utf-8", "replace").split("\0")):
        eintrag = git("ls-tree", "-l", stand, "--", name).decode("utf-8", "replace").split()
        gewoehnlich = len(eintrag) > 3 and eintrag[0] == "100644" and int(eintrag[3]) <= MAX_BYTES  # keine Verweise, nichts Ausführbares
        (tabellen if TABELLE.fullmatch(name) and gewoehnlich else rest).append(name)
    return tabellen, rest


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("vorschlag", help="Nummer des Pull Requests oder ein vorhandener Git-Stand")
    p.add_argument("--quellen", action="store_true")
    p.add_argument("--basis", default="main")
    a = p.parse_args()
    if a.vorschlag.startswith("-"):
        p.error("Ungültiger Vorschlag.")
    stand = a.vorschlag
    if stand.isdigit():
        stand = f"refs/beitrag/{a.vorschlag}"
        git("fetch", "-q", "origin", f"+refs/pull/{a.vorschlag}/head:{stand}")
    tabellen, rest = teile(stand, a.basis)
    with tempfile.TemporaryDirectory() as t:
        ort = Path(t) / "r"
        git("clone", "-q", "--no-checkout", str(WURZEL), str(ort))
        git("checkout", "-q", "-B", "main", git("rev-parse", a.basis).decode().strip(), ordner=ort)
        for name in tabellen:
            (ort / name).parent.mkdir(parents=True, exist_ok=True)
            (ort / name).write_bytes(git("show", f"{stand}:{name}"))
        r = subprocess.run([sys.executable, "-I", "pruefen.py", "--beitrag", *(["--quellen"] if a.quellen else [])],
                           cwd=ort, capture_output=True, text=True)
    print(r.stdout + r.stderr)
    print("## Umfang des Vorschlags\n" + "".join(f"- Tabelle, geprüft: {ascii(n)}\n" for n in tabellen))
    if rest:
        print("**Nicht geprüft und nicht ausgeführt, von Hand lesen:**\n" + "".join(f"- {ascii(n)}\n" for n in rest))
    sys.exit(2 if r.returncode or rest else 0)


if __name__ == "__main__":
    main()
