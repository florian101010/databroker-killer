#!/usr/bin/env python3
"""Prüft den Skill auf Fehler, die beim Lesen leicht durchrutschen. Nur Standardbibliothek, ändert nichts."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def pruefen(wurzel: Path) -> list[str]:
    skill = wurzel / "databroker-killer"
    fehler = []
    texte = {p: p.read_text(encoding="utf-8") for p in sorted(skill.rglob("*.md")) if "evals" not in p.parts}
    haupt = texte[skill / "SKILL.md"]

    beschreibung = re.search(r'^description: "(.*)"$', haupt, re.M)
    if not beschreibung or len(beschreibung[1]) > 1024:
        fehler.append("SKILL.md: Beschreibung fehlt oder ist länger als 1024 Zeichen")
    if len(haupt.splitlines()) > 500:
        fehler.append("SKILL.md: länger als 500 Zeilen")

    for pfad, text in texte.items():
        name = pfad.relative_to(skill)
        for ziel in re.findall(r"`((?:editionen|references|assets)/[^`<>]+?)`", text):
            if not (skill / ziel).exists():
                fehler.append(f"{name}: Verweis ins Leere: {ziel}")
        if text.count("```") % 2:
            fehler.append(f"{name}: Codeblock nicht geschlossen")
        if len(text.splitlines()) > 100 and pfad.name != "SKILL.md" and not re.search(r"^(Inhalt|Abschnitte)", text, re.M):
            fehler.append(f"{name}: über 100 Zeilen, aber kein Inhaltsverzeichnis am Anfang")
        if pfad.name != "SKILL.md" and str(name) not in haupt:
            fehler.append(f"{name}: in SKILL.md nicht verlinkt")
        spalten = None
        for nr, zeile in enumerate(text.splitlines(), 1):
            if zeile.startswith("|"):
                anzahl = zeile.count("|")
                if spalten not in (None, anzahl):
                    fehler.append(f"{name}:{nr}: Tabelle hat {anzahl - 1} statt {spalten - 1} Spalten")
                spalten = spalten or anzahl
            else:
                spalten = None

    for land in ("de", "eu"):
        for pfad in (skill / "editionen" / land).glob("*.md"):
            zeilen = [z for z in texte[pfad].splitlines() if z.startswith("|")]
            adressen = [m.lower() for z in zeilen for m in MAIL.findall(z.split("|")[2])]
            for doppelt in sorted({a for a in adressen if adressen.count(a) > 1}):
                fehler.append(f"{pfad.name}: Empfänger doppelt: {doppelt}")

    briefe = texte[skill / "editionen/de/briefe.md"]
    nummern = set(re.findall(r"^## (\d+) ", briefe, re.M))
    for pfad, text in texte.items():
        for nummer in set(re.findall(r"\bBrief (\d+)", text)) - nummern:
            fehler.append(f"{pfad.relative_to(skill)}: Brief {nummer} gibt es nicht")

    filterdatei = skill / "assets/gmail-filter.xml"
    werte = {e.get("name"): e.get("value") for e in ET.parse(filterdatei).iter() if e.get("name")}
    if werte.get("label") != "Databroker" or "shouldNeverSpam" in werte:
        fehler.append("gmail-filter.xml: falsches Label oder Spamschutz ausgeschaltet")

    for fall in sorted((skill / "evals").iterdir()):
        if not (fall / "prompt.md").exists() or not list((fall / "graders").glob("*.md")):
            fehler.append(f"evals/{fall.name}: Auftrag oder Bewertung fehlt")
    return fehler


if __name__ == "__main__":
    ergebnis = pruefen(WURZEL)
    print("\n".join(ergebnis) or "Alles in Ordnung")
    sys.exit(bool(ergebnis))
