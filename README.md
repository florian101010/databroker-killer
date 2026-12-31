# databroker-killer

Ein Skill für Claude, der persönliche Daten bei Adress- und Datenhändlern löschen und sperren lässt. Er schreibt die
Anträge als Gmail-Entwürfe, liest die Antworten, behält die Fristen im Blick und bereitet Beschwerden vor. Gesendet wird
nur nach ausdrücklicher Freigabe.

| Edition | Stand |
|---|---|
| Germany | vollständig, noch nicht mit echten Firmen erprobt |
| Europe | Grundstock |
| US | geplant |

Alle Editionen stecken in einem Skill mit gemeinsamem Ablauf. So gibt es jede Regel nur einmal, und Claude liest nur die
passende Edition.

Kein Programm, kein Server, kein gespeichertes Passwort. Der Skill besteht nur aus Text.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `databroker-killer/SKILL.md` | Ablauf und Grundregeln, für alle Länder gleich |
| `databroker-killer/editionen/de/` | Germany Edition: Recht, Briefe, Firmen, Behörden |
| `databroker-killer/editionen/eu/` | Europe Edition, Grundstock: Kontaktdatenbanken wie Apollo oder Lusha, englische Briefe |
| `databroker-killer/references/gmail-labels.md` | Kennung, Labels und Filter in Gmail |
| `databroker-killer/references/antworten.md` | Antworten einordnen, Fristen |
| `databroker-killer/references/neue-edition.md` | Anleitung für weitere Länder und Editionen |
| `databroker-killer/assets/gmail-filter.xml` | Filter zum Importieren in Gmail |
| `databroker-killer/evals/` | Testfälle mit erfundenem Postfach, sie kommen nicht ins Paket |

## Einrichten

1. Den Ordner `databroker-killer/` als ZIP packen. Der Ordner selbst muss oben im ZIP liegen.
2. In Claude unter „Customize“ > „Skills“ hochladen und einschalten.
3. Gmail als Connector verbinden.
4. Einmal den Gmail-Filter anlegen, Anleitung in `references/gmail-labels.md`.
5. Schreiben: „Lass meine Daten bei den großen Adresshändlern löschen.“

Persönliche Daten gehören nicht in dieses Repo. Anschrift und Status bleiben im Postfach.

## Verglichen mit anderen Projekten (Stand 31.12.2026)

Gelesen wurden Quelltext und Anleitungen. Nichts davon wurde installiert oder ausgeführt.

| Projekt | Arbeitsweise | Übernommen | Bewusst anders |
|---|---|---|---|
| [Drop It für Home Assistant](https://github.com/nadeo360/friedafetch-dropit) (MIT) | Integration mit eigenem Mailzugang, 802 Firmen im Standardlauf, mahnt selbst | Kennung im Betreff, Eingangsbestätigung zählt nicht als Antwort, Tageslimit | Kleine Wellen, Mahnung nur als Entwurf |
| [Unbroker](https://github.com/NousResearch/hermes-agent/tree/main/optional-skills/security/unbroker) | Agenten-Skill, bedient vor allem US-Formulare im Browser | Erst Zustimmung, fester Empfänger, erledigt nur mit Beleg, eine Sammelliste für Handarbeit, Sperre statt nur Löschung | Kein Browser, kein US-Schwerpunkt |
| [Delistd](https://github.com/drumandbytes/delistd) (MIT) | Eigenes Programm mit IMAP und großer geprüfter Firmenliste, Schwerpunkt EU | Prüfdatum und Quelle je Adresse, Echtheit von Antworten, Auskunfteien getrennt | Kein Programm, kein Mailpasswort |
| [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) (MIT) | Programm, verschickt und verfolgt Anträge massenhaft | Geprüfter deutscher Brief als Grundlage, Antworten auf Ausflüchte | Keine Massensendung |
| [data-broker-opt-out-skill](https://github.com/ghostayame/data-broker-opt-out-skill) (MIT) | Claude-Skill mit Chrome und Mail, USA | Eine Freigabe für Text und vollständige Empfängerliste, vorher Gesendet prüfen | DSGVO statt US-Recht |

Consumer Reports hat 2024 bezahlte Löschdienste vier Monate lang getestet: Zusammen entfernten sie 35 % der Einträge,
Handarbeit 70 % innerhalb einer Woche
([Bericht](https://advocacy.consumerreports.org/press_release/consumer-reports-evaluation-of-people-search-site-removal-services-finds-that-they-are-largely-ineffective/)).
Getestet wurden US-Personensuchmaschinen, auf deutsche Adresshändler lässt sich das nicht direkt übertragen.

## Quellen und Lizenzen

- Firmen und Behörden: [datenanfragen/data](https://github.com/datenanfragen/data) (CC0).
- Gegenprüfung der Adressen und Hinweise: [Delistd](https://github.com/drumandbytes/delistd) (MIT).
- Der deutsche Löschbrief ist eine eigene, gekürzte Fassung mit Ideen und einzelnen Formulierungen aus
  [german-letter-review.md](https://github.com/gary23w/f-ck_data_brokers/blob/main/docs/german-letter-review.md) (MIT).

Vor einer Veröffentlichung dieses Repos die MIT-Hinweise der drei Projekte vollständig beilegen.

## Grenzen

- Keine Rechtsberatung.
- Die Webseiten der Firmen wurden beim Erstellen nicht geöffnet. Der Skill prüft jede Adresse vor dem Versand.
- Firmen mit reinem Formularweg macht die Person selbst.
