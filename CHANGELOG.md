# Änderungen

Aufbau nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Nummern nach [SemVer](https://semver.org/lang/de/).

## [0.1.2] - 2027-01-01

Mehrere Firmen auf einmal anschreiben und auf einen Blick sehen, wer geantwortet hat.

- Symbole in der Übersicht: ✅ Firma hat sich gemeldet, ⏳ noch nichts zurück, ⚠️ du bist dran
- Meldet eine Mail eine Löschung, obwohl die Absenderprüfung fehlschlug, fragt Claude nicht mehr nach dem schon genannten
  Ergebnis, sondern bietet gleich eine Nachfrage bei der Firma an
- Umfang auf einmal wählen: Top 20 (empfohlen), Top 10 oder alle passenden, mit einer gemeinsamen Freigabe. Der Skill rät
  nicht mehr zu kleinen Schritten
- Nennt eine Firma nur ein Formular, geht der Antrag an die Adresse aus dem Impressum. Betrifft Global Group
- Bis zu 50 statt 20 Mails am Tag
- Alle 48 Empfänger der Germany Edition nachgeprüft: 45 auf einer Firmenseite bestätigt, 2 im Suchauszug einer
  Firmenseite gesehen, 1 offen. Der Stand steht jetzt bei jeder Firma
- Empfänger berichtigt: adressmonster.de, Adresskontor und yourdata
- Neue Hinweise: Deutsche Post Adress und infoscore nehmen Auskunftsanträge nicht per Mail an
- Steht die Adresse nicht im Impressum, sieht Claude auch auf den Unterseiten zum Datenschutz nach. Kommt Claude nicht auf die
  Seite, genügt ein Bildschirmfoto davon
- Nach dem Versand zeigt eine kurze Tabelle je Firma, ob der Eingang bestätigt ist, die Mail zurückkam oder noch nichts da ist
- Die erste geplante Prüfung meldet sich immer mit dem Stand jeder Firma, auch wenn noch keine Antwort da ist
- Neue Regeln für Antworten im Spamordner, auch für Mails mit Phishing-Warnung
- Eine fehlgeschlagene Absenderprüfung gilt nicht mehr automatisch als Fälschung, reicht aber nie für „erledigt“

## [0.1.1] - 2027-01-01

Erste Fassung, mit der echte Anträge verschickt wurden. Antworten stehen noch aus.

- Grafiken im README: farbige Überschriften auf dem iPhone scharf, Abstand zum folgenden Text
- Fehlt Gmail die Berechtigung für Labels, läuft der Antrag trotzdem weiter. Du wählst: ohne Labels oder Gmail neu verbinden
- Labels entstehen erst nach der Freigabe, zusammen mit den Entwürfen
- Klare Auswahl nach jedem Schritt: Fertige Entwürfe werden zum Senden, Ändern oder Liegenlassen vorgelegt
- Nach dem Versand wählst du, wie oft Claude nach Antworten sieht: einmal oder zweimal pro Woche, nur am Stichtag oder gar nicht
- Nach dem Versand ein angekündigter Blick, ob alles angekommen ist. Reine Eingangsbestätigungen lösen keine eigene Meldung aus
- Name, Anschrift und Gmail-Konto aus den eigenen Projektanweisungen werden nicht erneut abgefragt

## [0.1.0] - 2026-12-31

Erste Fassung. An einem echten Postfach noch nicht erprobt.

- Germany Edition mit Adresshändlern, Auskunfteien, Verzeichnissen, acht Briefen und allen Aufsichtsbehörden
- Europe Edition als Grundstock: internationale Kontaktdatenbanken und englische Briefe
- Gmail-Entwürfe, Kennung je Antrag, Statuslabels und ein Filter zum Importieren
- Ablauf für Personen mit Auskunftssperre oder geheimer Anschrift
- Ohne Gmail: fertige Briefe zum Kopieren
- Prüfskript mit Gegenprobe und Testfälle mit erfundenen Postfächern
- Klare Grenze im Postfach: nur suchen, lesen, eigene Entwürfe, eigene Labels und Versand nach Freigabe
- Vergleich jedes Briefs mit der Freigabe unmittelbar vor dem Versand
- Kurzbrief für alle, die nur die Werbung stoppen wollen
- README und Grafiken auch auf Englisch, mit Flaggen-Knöpfen zum Wechseln
- Fertiges ZIP zum Herunterladen bei jeder Fassung
