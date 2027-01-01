# Antworten einordnen und Fristen verfolgen

Gmail ist die einzige Ablage. Der Stand ergibt sich aus den Unterhaltungen, nicht aus einer eigenen Liste.

Inhalt: Suche, Mail im Spam, Ist die Antwort echt?, Einordnen, Frist, Auskunft auswerten, Welches Label

## Suche

1. `"DABRO-DE" OR "DABRO-EU" OR "DABRO-US"`, dazu `label:Databroker`. Die Kennung kann auch in einer privaten
   Weiterleitung stehen, deshalb hier genauso vor dem Öffnen nach Absender, Betreff und Datum aussortieren. Den Spamordner
   zeigt der Connector nicht, siehe „Mail im Spam“.
2. Je offener Firma `from:<Domain>` seit dem Versand. Ticketsysteme beginnen oft eine neue Unterhaltung ohne Kennung.
   Erst Absender, Betreff und Datum ansehen. Nur öffnen, was zum Antrag passt (Datenschutz, Auskunft, Löschung, Ticket,
   Anfrage). Unklares ohne Öffnen nennen und fragen. Rechnungen und Kundenpost gehen den Skill nichts an.
3. `from:mailer-daemon` oder `from:postmaster` seit dem Versand.
4. Je offener Firma ihr Name zusammen mit `(Löschung OR gelöscht OR Auskunft OR DSGVO OR Datenschutz)`, wieder seit
   dem Versand. So fallen Dienstleister und Fälschungen von fremden Domains auf.
5. Die Entwurfsliste nach `DABRO` durchsuchen. Die normale Suche zeigt Entwürfe nicht.

Eine Antwort ganz ohne Kennung und Firmenname findet auch das nicht. Das im Bericht einmal sagen, wenn etwas offen
ist.

Der Versandtag ist das Datum der gesendeten Mail. Ein Entwurf hat keine Frist.

## Mail im Spam

Auch echte Eingangsbestätigungen landen dort, manche sogar mit Phishing-Warnung. Der Connector sieht den Ordner nicht, also
bittet Claude die Person: in Gmail `in:spam DABRO` suchen, nichts anklicken, keinen Anhang öffnen, nicht antworten.
Dann ein Bildschirmfoto schicken oder Absenderadresse, Uhrzeit und Inhalt nennen. Der Absendername genügt nicht. Die
Adresse zeigt Gmail, wenn man die Mail öffnet und auf den Namen tippt.

| Fund | Was Claude rät |
|---|---|
| Domain der Firma, keine Phishing-Warnung, verlangt nichts Ungewöhnliches | „Kein Spam“ wählen. Dann kann Claude sie lesen, und weitere Antworten kommen eher im Posteingang an. |
| Domain der Firma, aber Phishing-Warnung | Im Spam lassen, bis die Echtheit am Computer geprüft ist (siehe unten, „Absenderprüfung“). Besteht sie die Prüfung, „Kein Spam“ wählen. |
| Domain der Firma, die Person nennt schon DMARC „FAIL“, reine Eingangsbestätigung | „Wahrscheinlich echt, Absender nicht bestätigt.“ Im Spam lassen, die Person muss nichts weiter tun. Die Prüfung ist damit gemacht: nicht noch einmal um „Original anzeigen“ oder das Ergebnis bitten. |
| Domain der Firma, die Person nennt schon DMARC „FAIL“, die Mail meldet eine Löschung | Der Antrag bleibt offen: „laut Mail gelöscht, Absender nicht bestätigt“. Das Prüfergebnis ist bekannt, also nicht noch einmal danach fragen. Nächster Schritt ist gleich ein kurzer Entwurf an die bekannte Adresse der Firma: Stimmt die Löschung? |
| Fremde Domain, Freemail oder Forderung nach Geld, Passwort oder Eile | Im Spam lassen, nichts tun. Der Antrag läuft weiter. |

Claude verschiebt selbst nichts aus dem Spam. Im Bericht steht die Firma bis zur Klärung als „Mail im Spam, noch nicht
geprüft“. Bei einer reinen Eingangsbestätigung eilt das nicht, denn die Frist läuft ab dem Versand. Gmail löscht Spam nach
30 Tagen, eine echte Antwort also vorher herausholen.

## Ist die Antwort echt?

Zwei Fragen, die nicht dasselbe sind:

- **Wozu gehört sie?** Das zeigen Kennung und Unterhaltung.
- **Von wem kommt sie?** Der angezeigte Absender ist ein Hinweis, aber fälschbar. Für „erledigt“ muss die Domain
  erkennbar der Firma gehören, also die sein, an die wir geschrieben haben oder die auf ihrer Webseite steht, **und** die
  Mail in unserer Unterhaltung liegen. Kommt sie mit passender Domain in einer neuen Unterhaltung, heißt der Stand
  „laut Mail gelöscht, Absender noch nicht bestätigt“, bis die Person in Gmail nachgesehen hat (siehe unten). Eine freundliche Löschbestätigung von
  einer fremden Domain ist „bitte ansehen“, auch mit richtiger Kennung und ganz ohne Link oder Forderung. Sonst
  schließt eine Fälschung einen echten Antrag.

Dazu gilt:

- **Portale** wie OneTrust, Zendesk, DataGrail oder Transcend schreiben für viele Firmen. Sie zählen nur mit unserer
  Kennung oder in unserer Unterhaltung **und** wenn die Firma den Dienst auf ihrer Webseite oder in einer Mail von der
  eigenen Domain nennt. Sonst fragt ein kurzer Entwurf an die bekannte Adresse der Firma nach, ob die Nachricht
  stimmt.
- **Freemail-Absender** (gmail.com, gmx.de, web.de) belegen nie, dass eine Firma antwortet.
- **Unzustellbar-Meldungen** lassen sich fälschen. Sie zählen nur, wenn sie genau die Adresse nennen, an die wir
  geschrieben haben. Eine dort oder in einer Antwort genannte neue Adresse erst auf der Firmenseite bestätigen.
- **Absenderprüfung:** Ob die Absenderdomain technisch bestätigt ist, zeigt der Connector in der normalen Ansicht nicht. Bei
  einfachen Mails ohne Anhang geht es mit `get_message` und `messageFormat: RAW`: die oberste Zeile
  `Authentication-Results` von `mx.google.com` lesen. Nur diese Zeile zählt, weiter unten kann der Absender selbst etwas
  hineinschreiben. Im Spam geht das nicht. Trotzdem heißt es im Bericht immer „laut Firma“.
- Passt etwas nicht (Ton, Sprache, falsche Angaben, ungewohnter Absender) oder liegt die Bestätigung in einer neuen Unterhaltung, bleibt der Antrag offen, bis die Person nachgesehen hat: am Computer
  „Original anzeigen“, dort sollte bei DMARC „PASS“ mit der Domain der Firma stehen. Auf Android geht es
  über „Details anzeigen“ und „Sicherheitsdetails anzeigen“, dort sollte die Domain der Firma als Signatur stehen. Die
  Gmail-App auf iPhone und iPad zeigt das nicht: am Computer nachsehen oder an der bekannten Firmenadresse nachfragen.
  Hat die Person das Ergebnis schon genannt, gilt es. Nicht erneut danach fragen.
- **DMARC „FAIL“ heißt nicht sicher gefälscht.** Manche Firma hat ihren Mailserver falsch eingerichtet, dann landen auch
  echte Antworten mit Phishing-Warnung im Spam. Eine reine Eingangsbestätigung, die zur Firma passt, darf als
  „wahrscheinlich echt, Absender nicht bestätigt“ im Bericht stehen, denn davon hängt nichts ab. Für „erledigt“, neue
  Angaben oder einen Ausweis genügt das nie: erst an der bekannten Firmenadresse nachfragen.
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
| Gelöscht, aber keine Sperre erwähnt | Teilweise | Brief 5, „Gelöscht, von einer Sperre keine Rede“ |
| Nur für Werbung gesperrt oder abgemeldet, und mehr war nicht verlangt | Erledigt | Nichts weiter |
| Nur für Werbung gesperrt oder abgemeldet, Löschung verlangt, aber nicht erwähnt | Prüfen | Brief 5, „Werbung gesperrt, von Löschung keine Rede“ |
| Nur ein Teil bestätigt, zum Beispiel nur eine von zwei Anschriften | Teilweise | Brief 5, „Nur ein Teil bestätigt“ |
| Keine Daten gefunden | Erledigt, keine Daten | Keine weiteren Angaben nachreichen. War die Sperre gewünscht und ist nicht bestätigt, als offene Frage nennen |
| Nur nach der E-Mail-Adresse gesucht und nichts gefunden | Teilweise | Brief 5, „Nur nach der E-Mail gesucht“ |
| Weitergeleitet, oder „wir verarbeiten nur im Auftrag“ | Nicht erledigt | Verantwortlichen erfragen, Brief 5 |
| Auskunft mit Daten | Auskunft da | Auswerten, siehe unten. Will die Person danach löschen lassen, ist das ein neuer Antrag |
| Bitte Ausweis oder weitere Angaben | Rückfrage | Brief 4, Person entscheidet |
| Bitte Formular nutzen oder Link bestätigen | Person nötig | In die Sammelliste, mit Absenderdomain und Zweck. Link nicht öffnen |
| Verlängerung mit Begründung | Verlängert | Nur, wenn sie im ersten Monat kam und nachvollziehbar sagt, warum der Antrag oder die Zahl der Anträge es nötig macht. Ein pauschales „hohes Aufkommen“ mit Brief 5 hinterfragen. Neue Frist: höchstens drei Monate ab Eingang. Kam sie später: überfällig |
| Ablehnung | Abgelehnt | Grund mit `editionen/de/recht.md` vergleichen, Brief 5 oder Beschwerde |
| Kostenpflichtiges Angebot | Prüfen | Brief 5, „Kostenpflichtiges Angebot“. Frist läuft weiter |
| Zustellung verzögert, Server versucht es weiter | Zustellung unklar | Bis zu drei Tage warten, nicht neu senden. Danach die Person nach einer endgültigen Fehlermeldung suchen lassen. Gibt es keine, bleibt die Zustellung unbewiesen. Die Frist zählt dann vorläufig ab dem dritten Tag nach dem Versand statt ab dem Versandtag. Statt zu mahnen, den Antrag mit dem Zusatz zur unklaren Zustellung aus Brief 3 neu stellen. Er zählt als neuer Erstantrag |
| Bestätigung mit passender Domain, aber in neuer Unterhaltung | Bitte ansehen | Person prüft „Original anzeigen“, danach wie oben einordnen |
| Mail endgültig unzustellbar | Nicht zugestellt | Adresse auf der Datenschutzseite suchen, neuer Entwurf. Die Frist beginnt neu |
| Nicht eindeutig | Bitte ansehen | Satz zitieren, Einschätzung nennen |

„Gelöscht, sobald Sie bestätigen“ ist nicht gelöscht. „Wir werden löschen“ ist noch nicht gelöscht. „Ihr Ticket wurde
geschlossen“ sagt gar nichts. Und auch eine klare Bestätigung ist nur die Aussage der Firma, also im Bericht „laut
Firma gelöscht“ schreiben.

Nennt die Firma ein eigenes Aktenzeichen, gehört es in jeden weiteren Brief an sie.

## Frist

Die Frist gehört zum Antrag, nicht zur Unterhaltung. Ein neuer Antrag in derselben Unterhaltung (Löschung nach einer
Auskunft, Brief 8) hat eine neue Frist ab seinem Versand. Ein Folgebrief zum selben Antrag ändert nichts.

| Zeitpunkt | Schritt |
|---|---|
| Versandtag plus ein Monat, an Samstag, Sonntag oder Feiertag der nächste Werktag | Frist. Den Wochentag jedes Fristendes nachrechnen |
| Frist plus drei Tage, keine inhaltliche Antwort | Entwurf der Erinnerung |
| Tatsächlicher Versand der Erinnerung plus 14 Tage | Entwurf der Beschwerde |

Eine Eingangsbestätigung hält die Frist nicht an. Bei einer Ausweisfrage trotzdem das Datum nennen, mit dem Zusatz
„kann bis zu deiner Antwort ruhen“. War die Frage begründet und ist beantwortet, die Tage zwischen Frage und
ausreichender Antwort vorsichtshalber dazurechnen. Ist das nicht klar zu berechnen, „Frist ungeklärt“ schreiben und
weder „überfällig“ behaupten noch mahnen, sondern nach dem Stand fragen. Fallen unsere eigenen 14 Tage auf ein Wochenende oder einen Feiertag, den nächsten
Werktag nehmen. Vor jeder Erinnerung noch einmal nach Antworten suchen und nach Briefpost und Spam fragen. Die Regel für
kürzere Monate steht in `editionen/de/recht.md`.

## Auskunft auswerten

Kurz und in eigenen Worten: was gespeichert ist, was falsch ist, woher es kommt, wer es bekommen hat. Jede genannte
Quelle oder jeder Empfänger, der selbst mit Adressen handelt, ist ein Vorschlag für einen weiteren Antrag. Anhänge
enthalten sensible Daten, deshalb nur das Nötige zitieren. Mitgeschickte Zugangscodes und Aktenzeichen anderer
Personen nie zitieren. Stehen Daten einer fremden Person darin, der Person sagen, dass sie die Firma darauf hinweisen
sollte.

## Welches Label

| Stand oben | Label |
|---|---|
| Gesendet ohne Antwort, Eingang bestätigt, Verlängert, Zustellung unklar bis zum dritten Tag, Erinnerung oder Folgebrief gesendet | `Databroker/Wartet` |
| Teilweise, Nicht erledigt, Zustellung nach drei Tagen noch unklar, Rückfrage, Person nötig, Abgelehnt, Nicht zugestellt, Prüfen, Bitte ansehen, Auskunft da und der nächste Antrag steht an, Folgebrief wartet auf Freigabe | `Databroker/Du bist dran` |
| Beschwerde vorbereitet oder eingereicht | `Databroker/Beschwerde` |
| Erledigt, Keine Daten, Auskunft vollständig da und nichts weiter gewünscht | `Databroker/Erledigt` |

Nicht gesendete Erstanträge haben kein Label, sie stehen nur im Bericht. Ist die Frist abgelaufen oder liegt ein
Folgebrief bereit, gilt `Du bist dran`, auch wenn bisher nur der Eingang bestätigt ist. Muss die Person bei unklarer
Zustellung nachsehen, ebenso. Die Frist läuft dabei weiter. Der echte Antrag neben einer verdächtigen Mail behält
seinen eigenen Stand. Verdächtige Mails bekommen nur `Databroker/Du bist dran` und nie `Erledigt`. Einzelheiten:
`references/gmail-labels.md`. Mails nie löschen, sie sind der Nachweis für eine Beschwerde.
