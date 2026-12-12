"""Wo Dateien liegen. Die Partei wählt die Umgebungsvariable PARTEI, zum Beispiel PARTEI=afd-2025."""
import os
from pathlib import Path

CODE = Path(__file__).resolve().parent
WURZEL = CODE.parent
PARTEI = os.environ.get("PARTEI", "afd-2025")
ORDNER = WURZEL / "parteien" / PARTEI
if not ORDNER.is_dir():
    raise SystemExit(f"Ordner fehlt: parteien/{PARTEI}")


def pfad(name):
    """Sucht zuerst bei der Partei, dann in den gemeinsamen Daten, dann im Code."""
    for ordner in (ORDNER, WURZEL / "gemeinsam", CODE):
        if (ordner / name).is_file():
            return ordner / name
    raise FileNotFoundError(name)
