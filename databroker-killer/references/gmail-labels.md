# Gmail: Kennung und Labels

Ziel: Im Postfach ist auf einen Blick zu sehen, welche Post durch diesen Skill läuft und wo die Person dran ist.

## Kennung

`DABRO-<Edition>-<6 Zeichen>`, zum Beispiel `DABRO-DE-7K2MPA`. Zeichen aus `ABCDEFGHJKLMNPQRSTUVWXYZ23456789`,
zufällig, je Firma neu, im Betreff und am Briefende. Die Edition steht für das Recht, auf das sich der Brief stützt,
nicht für den Sitz der Firma. Die Kennung verrät der Firma nichts und kommt in normaler Post nicht vor.

## Labels

| Label | Farbe | Bedeutung |
|---|---|---|
| `Databroker` | Blau | Gehört zu diesem Skill. Bleibt immer dran. |
| `Databroker/Wartet` | Gelb | Gesendet, die Firma ist dran. |
| `Databroker/Du bist dran` | Rot | Die Person muss etwas entscheiden oder tun. |
| `Databroker/Beschwerde` | Lila | Beschwerde vorbereitet oder eingereicht. |
| `Databroker/Erledigt` | Grün | Ausdrücklich bestätigt oder keine Daten vorhanden. |

Jede Unterhaltung trägt `Databroker` und höchstens **ein** Statuslabel. Beim Wechsel das neue setzen und das alte
entfernen. Die Edition steht schon in der Kennung und braucht kein eigenes Label. Suche dafür: `"DABRO-DE"`.

## Drei Wege, damit nichts fehlt

1. **Nach dem Senden** `Databroker` und `Databroker/Wartet` an die ganze Unterhaltung hängen (`Gmail:label_thread`).
   Entwürfe nehmen keine eigenen Labels an, und später eintreffende Mails erben sie laut
   [Gmail-Doku](https://developers.google.com/workspace/gmail/api/guides/labels) nicht. Deshalb nie nur nach dem Label
   suchen und bei jedem Lauf neu an die ganze Unterhaltung setzen.
2. **Gmail-Filter.** Er hängt `Databroker` an eingehende Mails mit der Kennung, sofort und ohne Claude, auch wenn die
   Firma eine neue Unterhaltung beginnt. Den Filter legt die Person einmal selbst an. Bietet
   der Connector ein Werkzeug dafür, darfst du es nach ihrem Ja mit genau den Werten unten übernehmen.
3. **Beim Prüfen.** Antworten ohne Kennung findet nur dieser Schritt: je offener Firma nach Absenderdomain seit dem
   Versand suchen, vor dem Öffnen nach Betreff und Datum aussortieren. Bei eindeutigem Bezug zum Antrag labeln. Werbung, Rechnungen oder Kontomails derselben Firma nicht.

Das Statuslabel ändert sich nur, wenn der Skill läuft. Wer es aktuell halten will, nutzt die geplante Prüfung.

## Filter einrichten (einmal je Gmail-Konto, am Computer)

Von Hand: Suchfeld, Symbol für Suchoptionen, dann

| Feld | Eintrag |
|---|---|
| Enthält die Wörter | `"DABRO-DE" OR "DABRO-EU" OR "DABRO-US"` |
| Danach „Filter erstellen“ | |
| Label anwenden | `Databroker` |
| Nie als Spam einstufen | **nicht** ankreuzen |

Alles andere leer lassen. „Nie als Spam“ bleibt aus, weil sonst jede Betrugsmail am Spamschutz vorbeikäme, die nur
`DABRO-DE` enthält. Dafür sucht die Person beim Prüfen einmal selbst mit `in:spam DABRO`. Alternativ
`assets/gmail-filter.xml` importieren: Einstellungen, „Filter und blockierte Adressen“, „Filter importieren“. Vorher
das Label `Databroker` anlegen.

Prüfen: Die Person schickt sich selbst von einer anderen Adresse eine Mail mit `DABRO-DE-TEST22` im Betreff. Trägt sie
das Label, passt alles. Den Filter nicht auf Absenderdomains erweitern, sonst landet auch normale Post dieser Firmen
darin.

## Rechte und Aufräumen

**Fehlt die Berechtigung für Labels,** nicht weiter versuchen und den Antrag nicht aufhalten. Suche und Entwürfe gehen oft
trotzdem, die Kennung findet alles wieder. Nur wenn Gmail ein Label wirklich ablehnt: nie
vorsorglich zum Neuverbinden raten, denn oft ist die Berechtigung schon da. Der Person dann einmal beide Wege anbieten:

> Labels gehen gerade nicht, weil Claude dafür die Berechtigung fehlt. Die Briefe sind davon nicht betroffen. Du hast die Wahl:
>
> - **Ohne Labels weiter:** Du musst nichts tun. Ich finde die Mails über die Kennung, nur die farbige Markierung in Gmail fehlt.
> - **Mit Labels:** Trenn Gmail in den Claude-Einstellungen unter Connectoren, verbinde es neu und hak bei Google alle
>   Berechtigungen an. Sag mir danach „Gmail ist neu verbunden“.

Die Wahl ist keine Bedingung fürs Senden. Die Antwort endet deshalb mit dem nächsten Schritt beim Brief, etwa „Schreib
„senden“, wenn der Brief raus soll“, nie mit „Sag ohne Labels oder neu verbunden, dann geht es weiter“. Antwortet die Person nicht darauf und gibt den Versand frei, geht es ohne Labels
weiter. Hat sie „ohne Labels“ gewählt, im selben Chat nicht erneut fragen. Nach dem Neuverbinden die Labels anlegen und an
schon gesendete Unterhaltungen hängen.

Labels anlegen und setzen gehört zum Auftrag und braucht keine Rückfrage je Mail. Nur Labels unter `Databroker`
anfassen, keine fremden. Nichts archivieren, löschen oder als gelesen markieren. Bei mehreren Gmail-Konten nur im
gewählten Konto, und erst, wenn feststeht, welches das ist. Bei reinen Wissensfragen nichts anlegen.
