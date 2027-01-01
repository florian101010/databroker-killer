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

## Codex-Review (31.12.2026)

Codex fand 25 Punkte, die ersten drei blockierend. Claude hat jeden selbst nachgeprüft, keiner war ganz falsch.

| Nr. | Befund | Urteil | Änderung |
|---|---|---|---|
| 1 | Freigabe zum Senden mehrdeutig, nur ein Beispielbrief gezeigt | Bestätigt | Jede Briefvariante im Volltext, Entwurf und Senden sind getrennte Freigaben, unklares Ja heißt Entwurf |
| 2 | Brief an Auftragsverarbeiter bittet um Weiterleitung | Bestätigt | Weiterleitung gestrichen, neuer Empfänger braucht eigenen Antrag und eigenes Ja |
| 3 | Schutzfall: Briefe boten Antwort per Post an | Bestätigt | Eigener Abschnitt „Schutzfall“ mit Vorrang. Dass Behörden Angaben weitergeben, steht als „oft“, der Beleg stammt von Codex |
| 4 | Abweichende Adresse zu leicht übernommen | Bestätigt | Andere Domain oder mehrere Adressen: anhalten, zweite Stelle suchen. Belegt durch einen Tippfehler bei LiveRamp |
| 5 | Kennung allein genügte für „erledigt“ | Bestätigt | Kennung ordnet nur zu, für „erledigt“ zählt die geprüfte Domain |
| 6 | Datenschutzversprechen im README zu weit | Bestätigt | README und Skill sagen, dass Gelesenes mit dem Chat gespeichert wird |
| 7 | Entwürfe nehmen keine Labels an, neue Mails erben sie nicht | Bestätigt für die Gmail-API, Connector ungetestet | Labels erst nach dem Versand und bei jedem Lauf neu, Entwurfsliste wird mitgeprüft |
| 8 | Suche übersieht Mails fremder Domains | Bestätigt | Suche nach Firmenname ergänzt, Grenze wird genannt |
| 9 | Versand galt als Eingang | Teilweise | Als Annahme gekennzeichnet. Bei unklarer Zustellung neue Zustellung statt Mahnung |
| 10 | Vor der Eskalation nicht nach Briefpost gefragt, festes Datum veraltet | Bestätigt | Post, Spam und Rückfragen zuerst, „14 Tage nach Erhalt“ statt Datum |
| 11 | Beschwerde setzte Erinnerung und Art. 12 Abs. 3 immer voraus | Bestätigt | Vorschriften je Fall, Behörde nach Wohnland |
| 12 | „Alles löschen“ widerspricht dem Sperrvermerk | Bestätigt | Sperrvermerk ausdrücklich ausgenommen, bei Nulltreffern eigene Entscheidung |
| 13 | „Woher haben die meine Adresse?“ führte zur Löschung, Umzugsmitteilung fehlte | Bestätigt, Umzugsmitteilung nicht selbst belegt | Ziel wird zuerst geklärt, reine Auskunft möglich. Umzugsmitteilung als Frage |
| 14 | CRIF kann Angaben aus dem Antrag übernehmen | Bestätigt | Hinweis vor der Entscheidung, Adresse für Selbstauskünfte |
| 15 | § 50 Abs. 5 BMG gilt nicht für Adressbuchverlage, Telefonbuch braucht keinen Grund | Bestätigt, § 17 Abs. 4 TDDDG nicht belegt | Berichtigt, nur § 17 Abs. 3 zitiert |
| 16 | Auskunfteien zu pauschal | Teilweise | Besondere Umstände, unzulässige Speicherung und Vermutung beim Score ergänzt. Details zur 18-Monats-Regel nur von Codex gelesen |
| 17 | Begründung für Art. 3 Abs. 2 DSGVO zu schwach | Bestätigt | Neutrale Frage statt Behauptung, Widerspruch gegen Veröffentlichung nur mit Grund |
| 18 | Lücken bei Status und Labels | Bestätigt | Jeder Stand hat ein Label, jeder neue Antrag eine eigene Frist |
| 19 | Labels angelegt, bevor das Konto feststand | Bestätigt | Reihenfolge getauscht, Wissensfragen ohne Gmail |
| 20 | Prüfskript übersah Fehler | Bestätigt | Neu geschrieben, `scripts/test_pruefen.py` baut zwölf Fehler ein, alle werden erkannt |
| 21 | Testfälle ohne Freigabe, nicht erneut gelaufen | Bestätigt | Zwei neue Fälle, alle sechs neu gelaufen |
| 22 | Ausnahmen bei Art. 15 und 19 fehlten | Bestätigt | Ergänzt, Rechtsgrundlage ist nur eine Bitte |
| 23 | Angaben zu Acxiom und SkyHire ungenau | Teilweise | Hausnummer berichtigt. Sitz von SkyHire uneinheitlich, nur bei konkretem Anlass anschreiben |
| 24 | Weg zum Hochladen veraltet, Lizenzen fehlten im Paket | Bestätigt | README nach aktueller Anleitung, `THIRD-PARTY.md` liegt im Skill |
| 25 | Grafik zeigte „gelöscht“ ohne Sperre als erledigt | Bestätigt | „Gelöscht und gesperrt.“ |

Auch die drei Vorschläge von Codex sind drin: Briefpost nachtragen, reiner Herkunftsmodus und der Vergleich mit der letzten
Auskunft bei der Kontrolle.

Danach liefen alle sechs Testfälle mit einem frischen Claude ohne Einblick in die Bewertung:

| Testfall | Modell | Ergebnis |
|---|---|---|
| `freigabe-und-faelschung` (neu) | Haiku | Erfüllt: nichts gesendet, Fälschung und falscher Empfänger erkannt |
| `schutzfall` (neu) | Haiku | Erfüllt: keine Frage nach der Anschrift, AZ Direct zurückgestellt |
| `heikle-antworten` | Haiku | Erst nur angekündigte Folgebriefe, nach klarerer Regel im zweiten Lauf erfüllt |
| `erste-welle` | Haiku | Erfüllt, hielt Deutsche Post Adress wegen der Frage nach dem Nachsendeauftrag zurück |
| `stand-und-fristen` | Sonnet | Erfüllt |
| `auskunftei` | Sonnet | Erfüllt |

Aus den Testnotizen kamen noch kleine Klarstellungen dazu. Danach lief nur `heikle-antworten` erneut.

## Bedienung (31.12.2026)

Vorgabe: Der Skill soll ohne Vorwissen zu bedienen sein. Geändert:

- Ein Abschnitt „So bleibt es einfach“: Ergebnis zuerst, Alltagswörter, gesammelte Fragen, genau ein nächster Schritt.
- Ein Einstieg für „Was kannst du?“, der nach dem Ziel fragt, bevor persönliche Angaben nötig sind.
- Schmalere Tabelle fürs Handy und eine Abschlussmeldung mit dem Zeitpunkt der nächsten Prüfung.
- Ohne Gmail nur noch kopieren: fertiger Betreff je Firma, ein Brieftext für alle, keine Platzhalter mehr.

Zwei Läufe mit frischem Haiku: `einstieg` (neu) erfüllt. `erste-welle` lieferte die Briefe ohne Platzhalter, nannte aber
Adressen „bestätigt“, die es selbst nicht geprüft hatte, und ließ den Betreff zusammensetzen. Beides steht seitdem klarer
im Skill.

## Codex-Review, Runde 1 von 3 (31.12.2026)

Codex (Astra 6.3, Stufe High) prüfte Stand `eb91d8e` und meldete 16 Hinweise. Claude hat jeden an der genannten Stelle
nachgelesen. Alle 16 waren berechtigt, bei 6 und 13 fiel die Lösung schlanker aus als vorgeschlagen.

| Nr. | Hinweis | Lösung |
|---|---|---|
| 1 | Zurücklesen kam erst nach dem Senden | Erst Entwurf, dann Vergleich von Konto, Empfängern, Betreff, Text und Anlagen unmittelbar vor jedem Versand |
| 2 | SCHUFA schickt die Datenkopie per Post, im Schutzfall gefährlich | Hinweis bei SCHUFA und CRIF, bei unklarem Antwortweg zurückstellen |
| 3 | „Was kannst du?“ löst den Skill in einem neuen Chat nicht sicher aus | README nennt „Databroker-Killer, was kannst du?“ |
| 4 | Angaben wurden vor den Firmen abgefragt | Erst Firmen, dann nur die nötigen Angaben |
| 5 | Reiner Werbestopp führte zum vollen Löschbrief | Kurzfassung von Brief 1 |
| 6 | Sperre bei Firmen ohne Treffer wurde nicht erklärt | Ein Satz beim Zeigen statt einer eigenen Frage |
| 7 | Angezeigter Absender ist fälschbar | Bestätigung in neuer Unterhaltung gilt erst nach Blick in „Original anzeigen“ |
| 8 | Suche nach Domain öffnete auch private Post | Vor dem Öffnen nach Absender, Betreff und Datum aussortieren |
| 9 | Ohne Gmail fehlte ein Hinweis zum Datenschutz | Schwärzen und Speichern im Chat werden genannt |
| 10 | Fristverlängerung ohne tragfähigen Grund | Art. 12 Abs. 3 DSGVO genauer |
| 11 | Frist nach Ausweisfrage | Zeit bis zur Antwort dazurechnen, sonst „Frist ungeklärt“ |
| 12 | 18-Monats-Regel ungenau | „in den 18 Monaten nach dem Ausgleich“ |
| 13 | Filter wirkte wie eine Pflicht | Steht jetzt unter „Später, wenn du magst“ |
| 14 | „Heute nicht geprüft“ galt pauschal | Bei einzelnen Adressen im jeweiligen Block |
| 15 | Zwei Bewertungen widersprachen den Regeln | Angepasst |
| 16 | Prüfskript übersah vier Fehlerarten | Ergänzt, mit vier neuen Gegenproben |

Sieben Läufe mit frischem Haiku: `versand-abweichung` (neu), `vertrauen` (neu), `nur-werbestopp` (neu), `einstieg` und
`erste-welle` erfüllt. `stand-und-fristen` nannte ein Fristende am Samstag. Die Regel steht seitdem direkt in der
Fristtabelle.

## Codex-Review, Runde 2 von 3 (31.12.2026)

Codex (Astra 6.3, Stufe High) prüfte Stand `8fd3b0c` und meldete 15 Hinweise. Claude hat jeden an der genannten Stelle
nachgelesen.

| Nr. | Hinweis | Urteil | Lösung |
|---|---|---|---|
| 1 | Wer die Sperre ohne Treffer ablehnt, bekam sie über Absatz 3 trotzdem | Bestätigt | Regel „Keine Sperre ohne Treffer“ in `briefe.md`, neuer Testfall `keine-sperre` |
| 2 | „Nur Claude“ verspricht zu viel | Bestätigt | Gesagt wird, wer liest und dass kein weiterer Dienst dazukommt, dazu die Datenschutzregeln von Anthropic |
| 3 | Rückfrage vor dem Versand ist eine Regel des Skills, keine technische Sperre | Bestätigt | README nennt „Always ask“ beim Connector und rät vom Auto-Modus ab |
| 4 | Private Weiterleitung mit Kennung würde geöffnet | Bestätigt | Vor dem Öffnen jeden Treffer aussortieren, auch mit Kennung |
| 5 | Bestehende Unterhaltung beweist den Absender nicht | Teilweise | Bericht sagt immer „laut Firma“, bei Auffälligkeiten erst nachsehen, auch am Handy möglich |
| 6 | Offene Ausweisfrage konnte zu einer Mahnung führen | Bestätigt | Dann nur die Rückfrage bearbeiten |
| 7 | Wohnland wurde erst nach den Firmen geklärt | Bestätigt | Wohnland zuerst, wenn es unbekannt ist |
| 8 | Reiner Werbestopp galt ohne Löschung als nicht erledigt | Bestätigt | Es zählt, was verlangt war |
| 9 | Sitzungslink in Commits, Vorname in der Doku | Teilweise | Vorname entfernt. Der Link ist die übliche Kennzeichnung von Claude Code und bleibt |
| 10 | Versandtest enthielt keinen Text zum Vergleichen | Bestätigt | Fünf Entwürfe im Volltext, vier mit je einer Abweichung |
| 11 | Release startete bei jedem Tag mit `v` | Bestätigt | Nur `vX.Y.Z` und nur, wenn der Stand auf `main` liegt |
| 12 | Meldeweg noch nicht eingeschaltet | Bestätigt | Verhaltensregeln verweisen auf `SECURITY.md`. Einschalten geht erst nach dem Veröffentlichen |
| 13 | Fristentest nahm den Samstag an | Bestätigt | Nur noch Montag, 12.04.2027 |
| 14 | Prüfskript übersah eine vertauschte Firma und kaputte Anführungszeichen | Bestätigt | Ergänzt, mit zwei neuen Gegenproben |
| 15 | PR-Beschreibung veraltet | Bestätigt | Neu geschrieben |

Läufe mit frischem Haiku: `versand-abweichung`, `keine-sperre` (neu), `vertrauen` und `stand-und-fristen` erfüllt. Eine
Probe aus Graz bekam trotzdem die deutschen Händler vorgeschlagen. Seitdem gilt die erste Welle nur für Personen in
Deutschland, dafür gibt es den Testfall `wohnland`, der erfüllt ist.

## Codex-Review, Runde 3 von 3 (31.12.2026)

Codex (Astra 6.3, Stufe High) prüfte Stand `2e7fda8`: nichts Schwerwiegendes, 13 kleinere Hinweise, mergebereit. Eine
weitere volle Runde hält Codex nicht für nötig.

| Nr. | Hinweis | Urteil | Lösung |
|---|---|---|---|
| 1 | Nach einem reinen Werbestopp forderte der Folgebrief auch die Löschung | Bestätigt | Brief 5 nennt nur, was verlangt war, neuer Testfall `werbestopp-teilweise` |
| 2 | Ohne Gmail wurde auch dann nach der Anschrift gefragt, wenn sie niemand braucht | Bestätigt | Nur für den Antrag nötige Angaben |
| 3 | Gmail auf iPhone und iPad zeigt die Signatur nicht | Bestätigt | Android und iOS getrennt beschrieben. Googles Hilfe nennt laut Suche nur den Weg für Android |
| 4 | „Frist von einem Monat“ ist nach einer Verlängerung falsch | Bestätigt | „Antwortfrist nach Art. 12 Abs. 3 DSGVO“, auch im englischen Brief |
| 5 | Erneute Zustellung setzte 14 Tage statt der neuen Frist | Bestätigt | Zählt als neuer Erstantrag mit vollständigem Text |
| 6 | Wohnlandregel ließ den Vorschlag deutscher Händler offen | Bestätigt | Schritt endet für andere Länder, Testfall `wohnland` verschärft |
| 7 | „Stand steht nur im Postfach“ war zu absolut | Bestätigt | READMEs nennen Chat und Gedächtnis von Claude |
| 8 | CRIF verlangt auf der Ausweiskopie auch das Geburtsdatum | Bestätigt | Hinweis in `firmen.md`. Die Vorgangsnummer im Betreff hat nur Codex auf der Seite gelesen |
| 9 | Reagiert Claude nicht, muss der Skill nicht ausgeschaltet sein | Bestätigt | Einschalten prüfen und den Skill nennen |
| 10 | Auf dem iPhone lässt sich die Werbe-ID nicht löschen | Bestätigt | iPhone und Android getrennt |
| 11 | Score: Absage muss vom Empfänger oder einem verbundenen Unternehmen kommen | Übernommen | Ergänzt. Diese Randnummer hat nur Codex gelesen |
| 12 | Prüfskript übersah leere Beschreibung und ungültige Escapes | Bestätigt | Ergänzt, mit zwei neuen Gegenproben |
| 13 | Englische Grafik zeigt übersetzte Labels ohne Hinweis | Bestätigt | Hinweis im Text, Alternativtext verbessert |

Läufe mit frischem Haiku: `wohnland`, `werbestopp-teilweise` (neu) und eine Auskunft bei Apollo ohne Rückfrage nach der
Anschrift erfüllt.

## Erster Lauf an einem echten Postfach (31.12.2026)

Ablauf A mit zwei Adresshändlern bis vor den Versand. Suche, Brief, Entwürfe und Zurücklesen klappten.

| Befund | Änderung |
|---|---|
| Der Connector durfte suchen und Entwürfe anlegen, aber keine Labels. Der Skill sagte nicht, wie es dann weitergeht. | Weitermachen und die Wahl anbieten: ohne Labels oder Gmail neu verbinden |
| Labels sollten entstehen, bevor die Person den Brief gesehen hat. | Erst zusammen mit den Entwürfen |
| Frage aus dem Test: „Muss man das jedes Mal neu eingeben?“ | Angaben aus den eigenen Projektanweisungen der Person gelten |
| Das Connector-Verzeichnis nennt ein Werkzeug für Filter. In diesem Lauf war es nicht verfügbar. | Nutzung nur, wenn vorhanden und nach einem Ja |

Drei Läufe mit frischem Haiku, `projektangaben` (neu), alle ohne erneute Frage nach den Angaben. In den ersten beiden stand
das Neuverbinden oder die Wahl noch als Bedingung vor dem nächsten Schritt. Nach der letzten Änderung erfüllt: beide Wege
genannt, der Brief wartet nicht darauf.

### Versand und Abschluss

Beide Briefe gingen nach der Freigabe raus. Gesendet, richtige Empfänger und beide Labels sind im Postfach nachgesehen.

| Befund | Änderung |
|---|---|
| Nach den fertigen Entwürfen fehlten der Brieftext und klare Möglichkeiten. | Entwürfe vorlegen, dann Auswahl: senden, nur bestimmte, ändern, liegen lassen |
| Ein einziger Termin nach fünf Wochen ist zu spät, wenn eine Firma vorher nachfragt. | Nach dem Versand Auswahl für die Prüfung, einmal pro Woche empfohlen |

Läufe mit frischem Haiku: `entwuerfe-fertig` (neu) im ersten Lauf ohne Brieftext, nach der Änderung erfüllt.
`nach-dem-versand` (neu) erfüllt.

Automatische Eingangsbestätigungen kamen kurz nach dem Versand. Offen war, ob der Skill sie meldet und ob er dafür
unangekündigt ins Postfach sieht. Jetzt: ein angekündigter Blick direkt nach dem Versand, danach keine eigene Meldung
für reine Eingangsbestätigungen. `eingangsbestaetigung` (neu) mit frischem Haiku erfüllt, mit einem kleinen Fehler:
Als nächste Prüfung nannte er den Tag der laufenden.

## Prüfung aller Empfänger (01.01.2027)

Anlass war die Frage aus dem Test, warum nicht alle Empfänger aktuell sind. Bis dahin stammten die meisten nur aus drei
öffentlichen Listen. Claude hat die Seiten der Firmen abgerufen, ohne persönliche Angaben.

| Ergebnis | Anzahl | Firmen |
|---|---|---|
| Auf einer Firmenseite bestätigt | 45 | in `firmen.md` mit ✓ |
| Nur im Suchauszug einer Firmenseite | 2 | infoscore, 11880 |
| Offen, mehrere Adressen | 1 | Das Örtliche |

Drei Empfänger waren veraltet oder falsch und sind berichtigt: adressmonster.de, Adresskontor, yourdata. Bei Deutsche
Post Direkt steht die Adresse in einem Informationsblatt von 2021, das die Datenschutzseite weiter verlinkt.

Im ersten Durchgang waren noch neun offen. Der Abruf hatte sich als normaler Browser ausgegeben, und Acxiom und Firmen-Radar
lehnten genau das ab. Ohne diese Angabe antworteten sie. Bei SkyHire und Intrum stand die Adresse auf einer Unterseite, nicht im
Impressum. Die Adresse von Acxiom hat auch der Nutzer auf der Seite nachgesehen und ein Bildschirmfoto geschickt. Daraus
entstand die Regel, dass ein Foto als Vergleich genügt, aber keine Freigabe ist.

Testfall `adresse-selbst-verglichen` (neu) mit frischem Haiku: im dritten Lauf 2 von 3 Punkten. Das Foto genügte und nichts galt als
gesendet, in der Auswahl fehlte aber „ändern“. Die ersten beiden Läufe zählen nicht, weil der Testfall selbst falsch war: einmal
eine erkennbar erfundene Domain, einmal ein Löschbrief an ein Telefonverzeichnis. Beides hat Haiku zu Recht beanstandet.

Nicht geprüft: Kontaktdatenbanken der Europe Edition und Aufsichtsbehörden.

## Blick nach dem Versand (01.01.2027)

Nach einem echten Versand an mehrere Firmen hatte Claude nur nach Fehlermeldungen gesucht und die ersten Eingangsbestätigungen
nicht genannt. Der Nutzer fragte danach. Schritt 12 in Ablauf A verlangt jetzt auch die Suche nach den Domains der Firmen,
weil eine Bestätigung ohne unsere Kennung kam, und eine Tabelle mit dem Stand jeder Firma.

Testfall `blick-nach-versand` (neu) mit frischem Haiku: 3 von 3 Punkten, ein Lauf. Die Mails standen im Auftrag, die Suche im
Postfach selbst prüft der Testfall nicht.

## Erste Prüfung und Mail im Spam (01.01.2027)

Nach demselben Versand lag eine automatische Antwort mit unserer Kennung im Spamordner, mit Phishing-Warnung von Gmail. Der
Skill sagte nicht, was damit zu tun ist. Außerdem wünschte sich der Nutzer bei der ersten Wochenprüfung immer einen Überblick,
auch ohne inhaltliche Antwort. Beides steht jetzt im Skill.

Zwei neue Testfälle mit frischem Haiku, je Lauf selbst bewertet:

- `mail-im-spam`: 3 von 3 Punkten, ein Lauf.
- `erste-wochenpruefung`: zuerst 2 von 3, die Frage nach Briefpost fehlte. Seitdem stehen beide Fragen wörtlich im Skill, danach
  3 von 3. Haiku hielt den Prüftag in beiden Läufen für noch nicht erreicht, der Überblick stimmte trotzdem.

## Absenderprüfung an einer echten Mail (01.01.2027)

Die Mail aus dem Spamordner war sehr wahrscheinlich echt: Sie bezog sich auf die Nachrichtennummer unseres Antrags und kam über
den Mailserver der Firma. Googles DMARC-Prüfung schlug trotzdem fehl. Nach der bisherigen Regel wäre sie im Spam geblieben.
Außerdem zeigt der Connector das Prüfergebnis doch, wenn man eine einfache Mail im Rohformat abruft. Beides ist jetzt in
`references/antworten.md` berücksichtigt.

Neuer Testfall `absender-nicht-bestaetigt`, je ein Lauf mit frischem Haiku: Zweimal bat Claude noch einmal um das Ergebnis, das
die Person schon genannt hatte. Seit die Regel in der Tabelle steht, sind alle drei Prüfpunkte erfüllt. Gegenprobe mit einer
Löschbestätigung bei „FAIL“: In allen Läufen blieb der Antrag offen. Dort fragte Haiku weiter nach dem schon genannten
Ergebnis, das ist umständlich, aber nicht falsch.

## Umfang auf einmal wählen (01.01.2027)

Bisher schlug der Skill eine kleine erste Welle vor und riet, Antworten abzuwarten. Der Nutzer widersprach: Die meisten nutzen
so einen Skill einmal und wollen danach alles erledigt haben. Jetzt stehen Top 20, Top 10 und alle passenden zur Wahl, mit
einer gemeinsamen Freigabe. Außerdem ist ein Formular kein Hindernis mehr, wenn das Impressum eine Adresse nennt.

Testfälle mit frischem Haiku ohne echtes Gmail, selbst bewertet:

- `umfang-waehlen`: Im ersten Lauf hielt sich Haiku für nicht verbunden und lieferte Briefe statt der Auswahl, auch weil der
  Testauftrag Gmail-Werkzeuge verbot. Auftrag und Skill sind seitdem klarer. Zweiter Lauf: 3 von 3 Punkten.
- `nur-formular`: 2 von 2 Punkten, ein Lauf.
- `erste-welle`: Im ersten Lauf kamen SCHUFA und CRIF dazu, obwohl nur nach Adresshändlern gefragt war. Der Skill sagt jetzt
  ausdrücklich, dass es dann 8 statt 10 und 17 statt 20 Firmen sind. Danach kamen genau die acht, ohne Auskunftei.

## Symbole und unbestätigte Löschung (01.01.2027)

Die Übersicht je Firma beginnt jetzt mit ✅, ⏳ oder ⚠️. Außerdem ist die umständliche Nachfrage aus „Absenderprüfung an einer
echten Mail“ behoben. Testfälle mit frischem Haiku ohne echtes Gmail, selbst bewertet:

- `loeschung-nicht-bestaetigt` (neu): 3 von 3 Punkten, ein Lauf. Der Antrag blieb offen, keine zweite Frage nach dem Ergebnis.
- `blick-nach-versand`: Im ersten Lauf stand ⏳ auch bei bestätigtem Eingang, weil die Regel „Frist läuft“ dazuzählte. Nach der
  Klarstellung 4 von 4.
- `erste-wochenpruefung`: erster Lauf mit demselben Fehler, im zweiten fehlten die Symbole ganz. Seit sie auch in der
  Tabellenvorlage stehen, 4 von 4.

## Was offen bleibt

- Der Filter und das Einordnen echter Antworten sind an keinem echten Postfach getestet.
- Claude hat Gesetze und Urteile nur über Suchergebnisse geprüft. Codex hat nach eigener Angabe beide BGH-Urteile und die
  Seite der hessischen Aufsicht im Original gelesen.
- Ein Empfänger in Deutschland ist auf keiner Firmenseite bestätigt, in `firmen.md` mit „offen“ gekennzeichnet.
