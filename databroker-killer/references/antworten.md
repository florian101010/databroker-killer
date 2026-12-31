# Antworten einordnen und Fristen verfolgen

Gmail ist die einzige Ablage. Der Stand ergibt sich aus den Unterhaltungen, nicht aus einer eigenen Liste.

## Suche

1. `"DABRO-DE" OR "DABRO-EU" OR "DABRO-US"`, dazu `label:Databroker`. Der Connector zeigt keinen Spam. Fehlt eine
   Antwort, die Person bitten, im Spamordner nach `DABRO` zu suchen.
2. Je offener Firma `from:<Domain>` seit dem Versand. Ticketsysteme beginnen oft eine neue Unterhaltung ohne Kennung.
3. `from:mailer-daemon` oder `from:postmaster` seit dem Versand.

Der Versandtag ist das Datum der gesendeten Mail. Ein Entwurf hat keine Frist.

## Ist die Antwort echt?

Der Absendername ist leicht zu fälschen. Vor „erledigt“ muss mindestens eines zutreffen: Die Antwort steht in unserer
Unterhaltung, sie nennt unsere Kennung, oder die Absenderdomain gehört erkennbar zur Firma. Dazu gilt:

- **Portale** wie OneTrust, Zendesk, DataGrail oder Transcend schreiben für viele Firmen. Sie zählen nur mit unserer
  Kennung oder in unserer Unterhaltung.
- **Freemail-Absender** (gmail.com, gmx.de, web.de) belegen nie, dass eine Firma antwortet.
- **Unzustellbar-Meldungen** lassen sich fälschen. Sie zählen nur, wenn sie genau die Adresse nennen, an die wir
  geschrieben haben. Eine dort oder in einer Antwort genannte neue Adresse erst auf der Firmenseite bestätigen.
- Ob die Absenderdomain technisch bestätigt ist, zeigt der Connector nicht. Bei Zweifeln kann die Person in Gmail
  „Original anzeigen“ öffnen. Dort sollte bei DMARC „PASS“ mit der Domain der Firma stehen.
- **Unsere Kennung allein ist kein Beweis.** Sie steht in jeder Weiterleitung unseres Briefs. Verlangt eine Mail mit
  Kennung etwas Ungewöhnliches, gilt trotzdem „bitte ansehen“.

Alles andere ist „bitte ansehen“, ebenso Mails, die Geld, Passwörter oder Eile verlangen. Der echte Antrag läuft
daneben mit seiner Frist weiter. Die Person kann die Firma über deren eigene Seite auf die Fälschung hinweisen, nötig
ist das nicht.

## Einordnen

Den ganzen Text lesen, nicht nur den Betreff. Bei mehreren Aussagen zählt die ungünstigere. Nur werten, was die Firma
neu schreibt: Unter der Antwort hängt oft unser eigener Brief, und dort steht auch „Löschung“.

| Die Firma schreibt | Stand | Nächster Schritt |
|---|---|---|
| „Wir haben Ihre Anfrage erhalten“, Ticketnummer | Eingang bestätigt | Frist läuft weiter |
| Nur „Ihr Ticket wurde geschlossen“ | Eingang bestätigt | Kein Ergebnis, Frist läuft weiter |
| Daten gelöscht und gesperrt | Erledigt | Herkunft und Empfänger notieren, falls genannt |
| Gelöscht, aber keine Sperre erwähnt | Fast erledigt | Kurz um Bestätigung der Sperre bitten |
| Nur für Werbung gesperrt oder abgemeldet, Löschung nicht erwähnt | Prüfen | Brief 5, „Werbung gesperrt, von Löschung keine Rede“ |
| Nur ein Teil bestätigt, zum Beispiel nur eine von zwei Anschriften | Teilweise | Brief 5, „Nur ein Teil bestätigt“ |
| Keine Daten gefunden | Erledigt, keine Daten | Keine weiteren Angaben nachreichen |
| Nur nach der E-Mail-Adresse gesucht und nichts gefunden | Teilweise | Brief 5, „Nur nach der E-Mail gesucht“ |
| Weitergeleitet, oder „wir verarbeiten nur im Auftrag“ | Nicht erledigt | Verantwortlichen erfragen, Brief 5 |
| Auskunft mit Daten | Auskunft da | Herkunft und Empfänger auswerten, siehe unten |
| Bitte Ausweis oder weitere Angaben | Rückfrage | Brief 4, Person entscheidet |
| Bitte Formular nutzen oder Link bestätigen | Person nötig | In die Sammelliste, mit Absenderdomain und Zweck. Link nicht öffnen |
| Verlängerung mit Begründung | Verlängert | Neue Frist: höchstens drei Monate ab Eingang |
| Ablehnung | Abgelehnt | Grund mit `editionen/de/recht.md` vergleichen, Brief 5 oder Beschwerde |
| Kostenpflichtiges Angebot | Keine Antwort | Auf kostenlose Auskunft bestehen |
| Zustellung verzögert, Server versucht es weiter | Zustellung unklar | Bis zu drei Tage warten, nicht neu senden. Danach die Person nach einer endgültigen Fehlermeldung suchen lassen. Gibt es keine, gilt die Mail als zugestellt, und die Frist läuft ab Versand |
| Mail endgültig unzustellbar | Nicht zugestellt | Adresse auf der Datenschutzseite suchen, neuer Entwurf. Die Frist beginnt neu |
| Nicht eindeutig | Bitte ansehen | Satz zitieren, Einschätzung nennen |

„Gelöscht, sobald Sie bestätigen“ ist nicht gelöscht. „Wir werden löschen“ ist noch nicht gelöscht. „Ihr Ticket wurde
geschlossen“ sagt gar nichts. Und auch eine klare Bestätigung ist nur die Aussage der Firma, also im Bericht „laut
Firma gelöscht“ schreiben.

Nennt die Firma ein eigenes Aktenzeichen, gehört es in jeden weiteren Brief an sie.

## Frist

| Zeitpunkt | Schritt |
|---|---|
| Versandtag plus ein Monat | Frist |
| Frist plus drei Tage, keine inhaltliche Antwort | Entwurf der Erinnerung |
| Erinnerung plus 14 Tage | Entwurf der Beschwerde |

Eine Eingangsbestätigung hält die Frist nicht an. Bei einer Ausweisfrage trotzdem das Datum nennen, mit dem Zusatz
„kann bis zu deiner Antwort ruhen“. Fallen unsere eigenen 14 Tage auf ein Wochenende oder einen Feiertag, den nächsten
Werktag nehmen. Vor jeder Erinnerung noch einmal nach Antworten suchen. Monats- und Wochenendregel stehen in
`editionen/de/recht.md`.

## Auskunft auswerten

Kurz und in eigenen Worten: was gespeichert ist, was falsch ist, woher es kommt, wer es bekommen hat. Jede genannte
Quelle oder jeder Empfänger, der selbst mit Adressen handelt, ist ein Vorschlag für die nächste Welle. Anhänge
enthalten sensible Daten, deshalb nur das Nötige zitieren. Mitgeschickte Zugangscodes und Aktenzeichen anderer
Personen nie zitieren. Stehen Daten einer fremden Person darin, der Person sagen, dass sie die Firma darauf hinweisen
sollte.

## Welches Label

| Stand oben | Label |
|---|---|
| Eingang bestätigt, Verlängert, Zustellung unklar bis zum dritten Tag, Erinnerung oder Folgebrief gesendet | `Databroker/Wartet` |
| Teilweise, Nicht erledigt, Zustellung nach drei Tagen noch unklar, Rückfrage, Person nötig, Abgelehnt, Nicht zugestellt, Prüfen, Bitte ansehen, Entwurf wartet auf Freigabe | `Databroker/Du bist dran` |
| Beschwerde vorbereitet oder eingereicht | `Databroker/Beschwerde` |
| Erledigt, Keine Daten, Auskunft vollständig da | `Databroker/Erledigt` |

Ist die Frist abgelaufen oder liegt ein Entwurf bereit, gilt `Du bist dran`, auch wenn bisher nur der Eingang
bestätigt ist. Muss die Person bei unklarer Zustellung nachsehen, ebenso. Die Frist läuft dabei weiter. Verdächtige
Mails bekommen nur `Databroker/Du bist dran` und nie `Erledigt`. Einzelheiten: `references/gmail-labels.md`. Mails nie
löschen, sie sind der Nachweis für eine Beschwerde.
