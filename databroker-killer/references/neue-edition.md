# Anderes Land oder neue Edition

Der Ablauf in `SKILL.md` gilt überall. Landesspezifisch sind nur Recht, Briefe, Firmen und Behörden.

## Solange die Edition fehlt

- **EU und EWR:** Die DSGVO gilt genauso. Rechte und Fristen aus `editionen/de/recht.md` nutzen, englische Briefe aus
  `editionen/eu/kontaktdatenbanken.md`. Örtliche Firmen und die Behörde recherchieren und als „recherchiert, nicht
  geprüft“ kennzeichnen.
- **Großbritannien:** UK GDPR, ähnlicher Aufbau. Im Brief „UK GDPR“ nennen. Behörde: ICO.
- **Schweiz:** eigenes Datenschutzgesetz (DSG). Die Artikel der DSGVO nicht einfach übernehmen.
- **USA:** Rechte hängen vom Bundesstaat ab, vieles läuft über Formulare. Kein DSGVO-Brief. Bundesstaat erfragen, das
  dort geltende Recht nachschlagen, Quelle nennen. In Kalifornien gibt es für Datenhändler die staatliche Plattform
  DROP.
- **Alle anderen:** zuerst das geltende Gesetz nachschlagen. Gibt es kein Löschrecht, eine höfliche Bitte ohne
  Paragrafen schreiben und das der Person sagen.

Nie ein Gesetz zitieren, das für die Person nicht gilt. Das macht den Brief angreifbar.

## Neue Edition anlegen

`editionen/<kürzel>/` mit denselben vier Dateien wie `editionen/de/`:

| Datei | Muss enthalten |
|---|---|
| `recht.md` | Rechte mit Fundstelle, Fristen, Ausnahmen, wer sich darauf berufen kann, Link zum amtlichen Text |
| `briefe.md` | Löschung und Sperre, Auskunft, Erinnerung, Beschwerde in der Landessprache |
| `firmen.md` | Auswahl (Top 10, Top 20, alle passenden), je Adresse mit Quelle und Prüfdatum |
| `behoerden.md` | Zuständige Behörde und Beschwerdeweg |

Danach:

1. Eine Zeile in die Tabelle „Editionen“ in `SKILL.md`, mit ehrlichem Stand.
2. Das Kürzel in Kennung und Filter: `references/gmail-labels.md` und `assets/gmail-filter.xml`. `DE`, `EU` und `US`
   stehen schon drin.
3. Mindestens ein Testfall in `evals/`.

Am Ablauf in `SKILL.md` und an den Labels ändert sich nichts. Muss man dort etwas ändern, gehört es vermutlich in die
Edition. Bei `EU` kommen Länder als Unterordner dazu, weil Recht und Fristen gleich sind und nur Firmen, Sprache und
Behörde wechseln. Bei `US` entscheidet der Bundesstaat, und viele Anträge laufen über Formulare statt Mail. Keine
Adressen aus dem Gedächtnis.
