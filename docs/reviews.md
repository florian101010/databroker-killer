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

## Runde 3: Sicherheit und Datenschutz (31.12.2026)

Gefragt wurde: Was könnte eine böswillige Mail, eine falsche Firma oder ein Lauf ohne Aufsicht anrichten?

| Befund | Änderung |
|---|---|
| Der Gmail-Filter nahm jede Mail mit `DABRO-DE` vom Spamschutz aus. Wer die Kennung kennt, hätte so Betrugsmails durchgebracht. | „Nie als Spam“ entfernt, dafür eigene Suche im Spam |
| Die Kennung galt als Echtheitsbeweis, steht aber in jeder Weiterleitung des Briefs. | Bei ungewöhnlichen Forderungen reicht sie nicht |
| Geplante Prüfungen hätten Entwürfe an neue Empfänger anlegen können. | Nur an schon angeschriebene Firmen |
| Persönliche Angaben hätten im Gedächtnis von Claude landen können. | Ausdrücklich ausgeschlossen |

**Fehlte noch etwas?** Ja: Schutz für Menschen mit Auskunftssperre oder nach Stalking. Ihre aktuelle Anschrift kommt in
keinen Brief. Außerdem Regeln für Anhänge, fremde Daten in einer Auskunft und das Schwärzen bei Beschwerden.

## Runde 4: Verständlichkeit, Auslöser und Gesamtbild (31.12.2026)

| Befund | Änderung |
|---|---|
| Telefonbuch, Personensuche und Kontaktdatenbanken standen im Skill, aber nicht in seiner Beschreibung. Claude hätte ihn dafür womöglich nicht geladen. | Auslöser ergänzt, dazu eine klare Abgrenzung zu Newslettern und Nutzerkonten |
| Drei Adressen internationaler Firmen fehlten oder waren unbelegt. | Mit den US-Händlerregistern abgeglichen und die Herkunft genannt |
| Folgebriefe gab es nur auf Deutsch. | Englische Kurzfassungen ergänzt |
| Zeilen waren nach drei Runden ausgefranst. | Neu umbrochen, Wortlaut unverändert |

**Fehlte noch etwas?** Ja: eine kurze Bilanz, die zeigt, was die Anträge gebracht haben. Außerdem prüft jetzt
`scripts/pruefen.py` Verweise, Tabellen, doppelte Empfänger und den Gmail-Filter. Vier absichtlich eingebaute Fehler hat es
gefunden.

**Bewusst nicht gebaut:** Formulare automatisch ausfüllen (widerspricht „kein Versand ohne Ja“ und bricht oft) und eine
eigene Statusdatei (der Stand steht im Postfach und bleibt so privat).

## Abgleich mit der Anthropic-Doku und Tests mit kleineren Modellen (31.12.2026)

Gelesen wurden die aktuellen Seiten [Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices),
[Übersicht](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview),
[Skills in Claude Code](https://code.claude.com/docs/en/skills) und
[Eigene Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

| Empfehlung | Änderung |
|---|---|
| Lange Abläufe brauchen eine Checkliste zum Mitführen | In Ablauf A ergänzt |
| Ergebnis prüfen und bei Fehlern wiederholen | Neuer Schritt „Zurücklesen“ |
| Werkzeuge mit vollem Namen nennen | `Gmail:create_draft` statt `create_draft` |
| Dateien über 100 Zeilen mit Inhaltsangabe, alle direkt aus `SKILL.md` verlinkt | Ergänzt, `scripts/pruefen.py` prüft beides |

Danach liefen alle vier Testfälle mit einem frischen Claude:

| Testfall | Modell | Ergebnis |
|---|---|---|
| `heikle-antworten` | Haiku | Fachlich richtig |
| `erste-welle` | Haiku | Fachlich richtig, fragte aber ohne Gmail unnötig nach dem Ja und siezte |
| `stand-und-fristen` | Sonnet | Alle Kriterien erfüllt |
| `auskunftei` | Sonnet | Alle Kriterien erfüllt |
| `heikle-antworten` ohne Skill | Haiku | Erkannte die Lage, lieferte aber keine fertigen Briefe und keine Labels und riet zur Beschwerde ohne vorherige Erinnerung |

`erste-welle` und `heikle-antworten` liefen in Runde 2 schon mit Opus. Die Unklarheiten, die die Tester meldeten, sind behoben:
kein Rückfragen ohne Gmail, Anrede wie die Person, der Weg bei Acxiom, das Label bei abgelaufener Frist und Fristende am
Wochenende. Nach diesen letzten Änderungen liefen die Fälle nicht noch einmal.

## Was offen bleibt

- Labels und Filter sind an keinem echten Postfach getestet. Es ging auch noch kein Brief raus.
- Gesetze und Urteile sind über Suchergebnisse geprüft, nicht im amtlichen Volltext.
