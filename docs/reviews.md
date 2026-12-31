# Review-Runden

Jede Runde hat zwei Teile: Fehler finden und beheben, danach fragen, ob dem Skill noch etwas fehlt.

## Runde 1: Recht, Briefe und Firmendaten (31.12.2026)

| Befund | Änderung |
|---|---|
| Telefonbuch: Der Brief ging ans Verzeichnis, der Eintrag kommt aber vom Anbieter und kehrt sonst zurück. | Zuerst zum Telefonanbieter (§ 17 Abs. 3 TDDDG) |
| Vier Firmen in Welle 1 und 2 führen Firmenadressen und bringen Privatpersonen nichts. | Eigener Abschnitt für Selbstständige |
| Vier Adressen waren schwächer belegt angegeben, als sie es sind. | Belege berichtigt |
| Eine berechtigte Ausweisfrage kann die Frist anhalten. Der Skill hätte zu früh gemahnt. | Regel in `recht.md` |
| Der Auskunftsteil zum Score war nach dem BGH-Urteil vom 21.10.2026 zu optimistisch. | Voraussetzung ergänzt |

**Fehlte noch etwas?** Ja: ein Brief für Verzeichnisse (Brief 7), ein Brief für falsche oder zu alte Einträge bei
Auskunfteien (Brief 8) und die Nachfrage, wenn eine Firma nur Kategorien von Empfängern nennt.
**Bewusst nicht:** eine „letzte Frist“ nach der zweiten Ablehnung. Die Beschwerde ist kostenlos, eine weitere Mahnung kostet nur Zeit.

**Nicht geprüft:** Gesetzestexte und Urteile nur über Suchergebnisse, nicht im Volltext. Firmenseiten nicht geöffnet.

## Runde 2: Ablauf an Testfällen (31.12.2026)

Zwei Testfälle liefen unabhängig mit einem frischen Claude, das nur den Skill und erfundene Daten kannte: `erste-welle` und
der neue Fall `heikle-antworten`. Beide Ergebnisse waren richtig. Die Stellen, an denen der Tester raten musste, sind behoben.
Dazu kam der Abgleich mit den echten Beschreibungen der Gmail-Werkzeuge.

| Befund | Änderung |
|---|---|
| Das Gmail-Werkzeug `reply` sendet sofort. Ein Folgebrief hätte ohne Freigabe rausgehen können. | Folgebriefe nur mit `create_draft` und festem Empfänger |
| Trefferlisten in Gmail können Adressen verändert zeigen. | Adressen nur aus der geöffneten Unterhaltung |
| Ohne Gmail war unklar, welche Schritte gelten. | Eigener Ablauf |
| „Zustellung verzögert“ hatte kein Ende, „Ticket geschlossen“ keinen Stand. | Regeln ergänzt |
| Unklar, ob fehlende Herkunft „erledigt“ verhindert. | Nein, sie bleibt eine offene Frage |
| Der Brief hatte Zeilenumbrüche mitten im Satz. | Beim Einsetzen entfernen |

**Fehlte noch etwas?** Ja: ein Satz für den Nachsendeauftrag, der Weg für ein Postfach als Datei und der Hinweis auf die
kostenlosen Schritte (Robinsonliste, Meldeamt) am Ende der ersten Welle.
