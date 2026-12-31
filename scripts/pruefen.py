#!/usr/bin/env python3
"""Prüft den Skill auf Fehler, die beim Lesen leicht durchrutschen. Nur Standardbibliothek, ändert nichts."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
OHNE_LINK = {"SKILL.md", "THIRD-PARTY.md"}
FILTER = {"hasTheWord": '"DABRO-DE" OR "DABRO-EU" OR "DABRO-US"', "label": "Databroker"}
APPS = "{http://schemas.google.com/apps/2006}"


def tabellen(text):
    """Liefert je Tabelle die Zeilen als Listen: (Zeilennummer, Zellen)."""
    tabelle = []
    for nr, zeile in enumerate(text.splitlines() + [""], 1):
        if zeile.startswith("|"):
            tabelle.append((nr, [z.strip() for z in zeile.strip().strip("|").split("|")]))
        elif tabelle:
            yield tabelle
            tabelle = []


def pruefe_empfaenger(texte, skill):
    fehler, gesehen = [], {}
    for pfad, text in texte.items():
        if "editionen" not in pfad.parts:
            continue
        name = pfad.relative_to(skill)
        for tabelle in tabellen(text):
            kopf = tabelle[0][1]
            spalte = next((i for i, k in enumerate(kopf) if k in ("Empfänger", "E-Mail")), None)
            if spalte is None:
                if any(MAIL.fullmatch(z) for _, zellen in tabelle for z in zellen):
                    fehler.append(f"{name}:{tabelle[0][0]}: Adressen, aber keine Spalte „Empfänger“ oder „E-Mail“")
                continue
            for nr, zellen in tabelle[2:]:
                wert = zellen[spalte] if spalte < len(zellen) else ""
                if wert.startswith("Formular: "):
                    continue
                if not MAIL.fullmatch(wert):
                    fehler.append(f"{name}:{nr}: keine gültige Empfängeradresse: {wert or 'leer'}")
                elif wert.lower() in gesehen:
                    fehler.append(f"{name}:{nr}: Empfänger doppelt: {wert} (auch {gesehen[wert.lower()]})")
                else:
                    gesehen[wert.lower()] = f"{name}:{nr}"
    if not gesehen:
        fehler.append("Keine Empfängertabelle gefunden")
    listen = "\n".join(texte.values())
    for firma, adresse in re.findall(r"^\s*(\S.*)\n\s*An: (\S+)$", texte[skill / "SKILL.md"], re.M):
        if not re.search(rf"^\| {re.escape(firma)}[^|]*\| {re.escape(adresse)} \|", listen, re.M):
            fehler.append(f"SKILL.md: Beispielempfänger gehört laut Liste nicht zu {firma}: {adresse}")
    return fehler


def anker(ueberschrift):
    """Sprungziel, wie GitHub es aus einer Überschrift bildet."""
    return re.sub(r"[^\w\- ]", "", ueberschrift.strip().lower()).replace(" ", "-")


def pruefe_readmes(wurzel):
    """Beide Sprachfassungen haben denselben Aufbau, dieselben Ziele und keine toten Verweise."""
    fehler, aufbau = [], []
    for name in ("README.md", "README.en.md"):
        if not (wurzel / name).exists():
            return [f"{name} fehlt"]
        text = (wurzel / name).read_text(encoding="utf-8")
        ziele = re.findall(r'(?:href|src|srcset)="([^"]+)"', text) + re.findall(r"\]\(([^)\s]+)\)", text)
        titel = {anker(t) for t in re.findall(r"^#+ (.+)$", text, re.M)}
        for ziel in ziele:
            datei, _, sprung = ziel.partition("#")
            if ziel.startswith("#") and sprung not in titel:
                fehler.append(f"{name}: Sprungziel fehlt: {ziel}")
            elif datei and "://" not in ziel and not (wurzel / datei).exists():
                fehler.append(f"{name}: Verweis ins Leere: {ziel}")
        extern = {z for z in ziele if "://" in z and "shields.io" not in z}
        tabellenzeilen = len(re.findall(r"^\|", text, re.M))
        aufbau.append((len(re.findall(r"^## ", text, re.M)), tabellenzeilen, extern))
    if aufbau[0] != aufbau[1]:
        fehler.append("README.md und README.en.md: Abschnitte, Tabellenzeilen oder externe Verweise weichen ab")
    return fehler


def pruefe_filter(datei):
    eintraege = [e for e in ET.parse(datei).getroot() if e.tag.endswith("entry")]
    if len(eintraege) != 1:
        return ["gmail-filter.xml: es muss genau ein Filter sein"]
    werte = [(e.get("name"), e.get("value")) for e in eintraege[0].iter(f"{APPS}property")]
    if sorted(werte) != sorted(FILTER.items()):
        return ["gmail-filter.xml: nur die drei Kennungen suchen und das Label Databroker setzen, sonst nichts"]
    return []


def pruefen(wurzel: Path) -> list[str]:
    skill = wurzel / "databroker-killer"
    fehler = []
    texte = {p: p.read_text(encoding="utf-8") for p in sorted(skill.rglob("*.md")) if "evals" not in p.parts}
    haupt = texte[skill / "SKILL.md"]

    block = re.match(r"---\n(.*?)\n---\n", haupt, re.S)
    kopf = block[1] if block else ""
    if not block:
        fehler.append("SKILL.md: YAML-Kopf fehlt oder ist nicht geschlossen")
    if not re.search(r"^license: MIT$", kopf, re.M):
        fehler.append("SKILL.md: „license: MIT“ fehlt im Kopf")
    if not re.search(rf"^name: {re.escape(skill.name)}$", kopf, re.M):
        fehler.append("SKILL.md: Name fehlt oder weicht vom Ordner ab")
    # Nur Escapes, die YAML in doppelten Anführungszeichen kennt und die hier gebraucht werden.
    beschreibung = re.search(r'^description: "((?:[^"\\]|\\["\\/nt])*)"$', kopf, re.M)
    if not beschreibung or not beschreibung[1].strip() or len(beschreibung[1]) > 1024:
        fehler.append("SKILL.md: Beschreibung fehlt, ist leer, ungültig oder länger als 1024 Zeichen")
    if len(haupt.splitlines()) > 500:
        fehler.append("SKILL.md: länger als 500 Zeilen")

    for pfad, text in texte.items():
        name = pfad.relative_to(skill)
        for ziel in re.findall(r"`((?:editionen|references|assets)/[^`<>]+?)`", text):
            if not (skill / ziel).exists():
                fehler.append(f"{name}: Verweis ins Leere: {ziel}")
        if text.count("```") % 2:
            fehler.append(f"{name}: Codeblock nicht geschlossen")
        if pfad.name not in OHNE_LINK:
            if len(text.splitlines()) > 100 and not re.search(r"^(Inhalt|Abschnitte)", text, re.M):
                fehler.append(f"{name}: über 100 Zeilen, aber kein Inhaltsverzeichnis am Anfang")
            if str(name) not in haupt:
                fehler.append(f"{name}: in SKILL.md nicht verlinkt")
        for tabelle in tabellen(text):
            spalten = len(tabelle[0][1])
            for nr, zellen in tabelle:
                if len(zellen) != spalten:
                    fehler.append(f"{name}:{nr}: Tabelle hat {len(zellen)} statt {spalten} Spalten")

    lizenzen = [p.read_text(encoding="utf-8") if p.exists() else "" for p in (wurzel / "LICENSE", skill / "LICENSE")]
    if not lizenzen[0] or lizenzen[0] != lizenzen[1]:
        fehler.append("LICENSE: fehlt oder weicht im Skill-Ordner ab")

    fehler += pruefe_empfaenger(texte, skill)

    nummern = re.findall(r"^## (\d+) ", texte[skill / "editionen/de/briefe.md"], re.M)
    if nummern != [str(i) for i in range(1, len(nummern) + 1)]:
        fehler.append("briefe.md: Briefnummern doppelt oder lückenhaft")
    for pfad, text in texte.items():
        for nummer in sorted(set(re.findall(r"\bBrief (\d+)", text)) - set(nummern)):
            fehler.append(f"{pfad.relative_to(skill)}: Brief {nummer} gibt es nicht")

    fehler += pruefe_readmes(wurzel)
    fehler += pruefe_filter(skill / "assets/gmail-filter.xml")

    for fall in sorted((skill / "evals").iterdir()):
        if not (fall / "prompt.md").exists() or not list((fall / "graders").glob("*.md")):
            fehler.append(f"evals/{fall.name}: Auftrag oder Bewertung fehlt")
    return fehler


if __name__ == "__main__":
    ergebnis = pruefen(WURZEL)
    print("\n".join(ergebnis) or "Alles in Ordnung")
    sys.exit(bool(ergebnis))
