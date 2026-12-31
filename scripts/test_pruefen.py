#!/usr/bin/env python3
"""Baut je einen Fehler in eine Kopie des Skills ein. pruefen.py muss jeden finden."""
import shutil
import sys
import tempfile
from pathlib import Path

from pruefen import WURZEL, pruefen

DE, EU, XML = "editionen/de/", "editionen/eu/kontaktdatenbanken.md", "assets/gmail-filter.xml"
FAELLE = [
    ("Behörde doppelt", DE + "behoerden.md", "poststelle@lda.bayern.de", "poststelle@lfdi.bwl.de"),
    ("gleiche Adresse in DE und EU", EU, "privacy@kaspr.io", "datenschutz@az-direct.com"),
    ("Adresse ohne @", DE + "firmen.md", "| datenschutz@capaneo.de |", "| datenschutz.capaneo.de |"),
    ("Filter ohne EU", XML, ' OR "DABRO-EU"', ""),
    ("Filter mit falschem Suchfeld", XML, "'hasTheWord'", "'subject'"),
    ("Filter leitet weiter", XML, "  </entry>", "    <apps:property name='forwardTo' value='x@example.org'/>\n  </entry>"),
    ("Filter umgeht den Spamschutz", XML, "  </entry>", "    <apps:property name='shouldNeverSpam' value='true'/>\n  </entry>"),
    ("falscher Skill-Name", "SKILL.md", "name: databroker-killer", "name: Databroker Killer"),
    ("Briefnummer doppelt", DE + "briefe.md", "## 4 Antwort", "## 3 Antwort"),
    ("Brief gibt es nicht", "SKILL.md", "Brief 7", "Brief 17"),
    ("Verweis ins Leere", "SKILL.md", "`references/antworten.md`", "`references/antwort.md`"),
    ("Spalte zu viel", DE + "recht.md", "| Berichtigung | 16 |", "| Berichtigung | 16 | |"),
    ("Kopf nicht geschlossen", "SKILL.md", "license: MIT\n---\n", "license: MIT\n"),
    ("falsche Lizenz im Kopf", "SKILL.md", "license: MIT", "license: GPL-3.0"),
    ("Spalte falsch benannt", DE + "firmen.md", "| Firma | Empfänger |", "| Firma | Empfaenger |"),
    ("Beispielempfänger verfälscht", "SKILL.md", "An: datenschutz@az-direct.com", "An: datenschutz@az-direkt.com"),
    ("Beispielempfänger einer anderen Firma", "SKILL.md", "An: datenschutz@az-direct.com", "An: datenschutz@capaneo.de"),
    ("Anführungszeichen im Kopf", "SKILL.md", 'description: "', 'description: "Der "beste" Skill. '),
    ("Leere Beschreibung", "SKILL.md", 'description: "', 'description: ""\nalt: "'),
    ("Ungültiges Escape", "SKILL.md", 'description: "', 'description: "\\q '),
    ("englische README ohne Abschnitt", "../README.en.md", "## Limits\n", ""),
    ("README mit totem Sprungziel", "../README.md", 'href="#einrichten"', 'href="#einrichtung"'),
    ("README verweist ins Leere", "../README.en.md", "](CONTRIBUTING.md)", "](CONTRIBUTE.md)"),
    ("Lizenz weicht ab", "LICENSE", "MIT License", "Andere Lizenz"),
]


def main():
    fehlschlag = [f"Ausgangsstand nicht sauber: {f}" for f in pruefen(WURZEL)]
    for name, datei, alt, neu in FAELLE:
        with tempfile.TemporaryDirectory() as ordner:
            skill = Path(ordner) / "databroker-killer"
            shutil.copytree(WURZEL / "databroker-killer", skill)
            for zusatz in WURZEL.iterdir():
                if zusatz.is_file():
                    shutil.copy(zusatz, ordner)
            for zusatz in ("docs", "scripts"):
                shutil.copytree(WURZEL / zusatz, Path(ordner) / zusatz)
            text = (skill / datei).read_text(encoding="utf-8")
            if alt not in text:
                fehlschlag.append(f"{name}: Ausgangstext fehlt in {datei}")
                continue
            if pruefen(Path(ordner)):
                fehlschlag.append(f"{name}: Kopie schon vor dem Einbau fehlerhaft")
            (skill / datei).write_text(text.replace(alt, neu, 1), encoding="utf-8")
            if not pruefen(Path(ordner)):
                fehlschlag.append(f"{name}: nicht erkannt")
    print("\n".join(fehlschlag) or f"Alle {len(FAELLE)} eingebauten Fehler erkannt")
    return bool(fehlschlag)


if __name__ == "__main__":
    sys.exit(main())
