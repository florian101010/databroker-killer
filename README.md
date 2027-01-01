<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/kopf.svg#still">
  <img src="docs/assets/readme/kopf.svg" width="100%" alt="Databroker-Killer. Ein Papierflieger startet an einem gelben Briefkasten und trifft den Turm eines Datenhändlers. Die Fenster mit den gespeicherten Personen gehen aus.">
</picture>
</p>

<h1 align="center">Databroker-Killer</h1>

<p align="center">
  <img src="docs/assets/readme/sprache-de-aktiv.svg" height="36" alt="Deutsch, diese Seite">
  <a href="README.en.md"><img src="docs/assets/readme/sprache-en.svg" height="36" alt="Read in English"></a>
</p>

<p align="center">
  <strong>Hol deine Daten bei Adress- und Datenhändlern heraus.</strong><br>
  Ein Skill für Claude. Er schreibt die Löschanträge in dein Gmail, liest die Antworten,<br>
  zählt die Fristen mit und lässt Ausflüchte nicht durchgehen.
</p>

<p align="center">
  <a href="#einrichten"><strong>Einrichten</strong></a> · <a href="#alles-bleibt-in-claude-und-deinem-gmail">Vertrauen</a> · <a href="#editionen">Editionen</a> · <a href="#so-läuft-es-ab">Ablauf</a> · <a href="#verglichen-mit-anderen-projekten">Vergleich</a> · <a href="docs/reviews.md">Prüfberichte</a>
</p>

<p align="center">
  <a href="https://github.com/florian101010/databroker-killer/actions/workflows/pruefen.yml"><img src="https://github.com/florian101010/databroker-killer/actions/workflows/pruefen.yml/badge.svg?branch=main" alt="Prüfung"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Lizenz-MIT-a6e3a1?style=flat-square" alt="Lizenz MIT"></a>
</p>

## Ein Satz genügt

> Lass meine Daten bei den großen Adresshändlern löschen.

Du wählst **Top 20** (empfohlen), **Top 10** oder **alle passenden**. Claude zeigt dir jeden Brief und die
vollständige Empfängerliste und fragt dann einmal nach deinem Ja für alle. Vorher geht keine Nachricht an eine Firma oder
Behörde.

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/freigabe.svg#still">
  <img src="docs/assets/readme/freigabe.svg" width="100%" alt="Kein Versand ohne dein Ja. Entwürfe warten, bis du sie freigibst.">
</picture>
</p>

Nicht sicher, womit du anfängst? Schreib „Databroker-Killer, was kannst du?“, dann fragt Claude nach deinem
Ziel. Kommandos musst du dir keine merken.

| Das sagst du | Das passiert |
|---|---|
| **Neue Werbepost**<br>„Woher haben die meine Adresse?“ | Eine Auskunftsanfrage an den Adressgeber aus dem Werbebrief. Löschen kannst du danach, wenn du willst. |
| **Stand abfragen**<br>„Wer hat wirklich gelöscht?“ | Eine Tabelle mit ✅, ⏳ oder ⚠️, Frist und nächstem Schritt je Firma. „Anfrage erhalten“ zählt nicht als gelöscht. |
| **SCHUFA und CRIF**<br>„Was steht über mich drin?“ | Eine kostenlose Datenkopie statt eines Löschbriefs, denn löschen geht dort meist nicht. |
| **Keine Antwort**<br>„Die melden sich nicht.“ | Eine Erinnerung nach Fristende, danach eine fertige Beschwerde für die zuständige Behörde. |

## Alles bleibt in Claude und deinem Gmail

Der Skill ist eine Anleitung in Textform, die Claude liest. Er nutzt den Gmail-Connector, den du in Claude selbst verbindest
oder schon verbunden hast. Es kommt kein weiterer Dienst dazu, der dein Postfach sieht.

| Frage | Antwort |
|---|---|
| **Wer greift auf mein Postfach zu?** | Claude, über den Gmail-Connector von Claude. Der Skill hat keinen eigenen Zugang, und es kommt kein weiterer Dienst dazu. |
| **Was passiert im Postfach?** | Claude sucht passende Mails, legt Entwürfe an und setzt die Labels unter `Databroker`. Gesendet wird nur, was du freigibst. Deine Mails werden nicht gelöscht, verschoben oder weitergeleitet. |
| **Muss ich etwas installieren oder ein Passwort eingeben?** | Nein. Kein Programm, kein Server, kein Mailpasswort. Du lädst nur den Skill in Claude hoch. |
| **Bekommen die Autoren dieses Projekts etwas mit?** | Nein. Der Skill meldet nichts zurück und enthält keine Statistik. |
| **Was speichert Anthropic?** | Was Claude aus deinen Mails liest, liegt mit im Chat. Löschst du den Chat, wird es laut Anthropic mit gelöscht ([Anthropic zu Gmail](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)). Es gelten deine Datenschutz-Einstellungen in Claude. Ist dort das [Gedächtnis](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) eingeschaltet, kann Claude sich Teile des Chats zusammenfassen. Bei heiklen Anträgen schaltest du es besser vorher aus. |
| **Kann ich nachsehen?** | Ja, jede Zeile liegt offen in [`databroker-killer/`](databroker-killer). Nur einige Testfälle enthalten ein kleines Skript, das ihre Beispieldatei kopiert. Es gehört nicht ins ZIP. |

Den Gmail-Connector kannst du in Claude jederzeit trennen. Ohne ihn schreibt der Skill dir die Briefe als Text, und du
fügst Antworten selbst ein. Schwärze dabei Zugangscodes, Ausweisnummern und Daten anderer Personen, denn der Chat wird
gespeichert.

## Einrichten

Du brauchst Claude mit eingeschalteter Codeausführung („Settings“ > „Capabilities“). Gmail ist empfohlen, aber kein Muss.

1. **Herunterladen.** Das fertige [`databroker-killer.zip`](https://github.com/florian101010/databroker-killer/releases/latest/download/databroker-killer.zip).
   Nicht entpacken. Selbst packen geht auch: `zip -r databroker-killer.zip databroker-killer -x '*/evals/*'`
2. **Hochladen.** In Claude „Plugins“ > „Add“ > „Upload plugin“. Zeigt deine Seitenleiste noch „Customize“, dann dort
   „Skills“ > „+“ > „Create skill“ > „Upload a skill“ ([Anleitung](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
3. **Gmail verbinden.** Als Connector in Claude. Ohne Gmail bekommst du die Briefe als Text. Der Skill fragt vor jedem
   Versand. Soll Claude zusätzlich technisch nachfragen, stell beim Connector unter „Permissions“ das Senden auf „Always
   ask“ und nutze nicht den Auto-Modus. Diese Einstellung hat nicht jedes Konto.
   **Für die farbigen Labels** braucht Claude eine eigene Berechtigung. Ist sie schon da, musst du nichts tun. Nur wenn Claude
   meldet, dass sie fehlt, trenn Gmail in Claude, verbinde es neu und hak bei Google alle Berechtigungen an. Oder du
   machst ohne Labels weiter, die Anträge laufen genauso.
4. **Loslegen** mit dem Satz von oben. Reagiert Claude nicht darauf, prüf in derselben Liste, ob der Skill
   eingeschaltet ist, und nenn ihn beim Namen: „Nutze den Databroker-Killer.“

**Später, wenn du magst:** ein Gmail-Filter, der Antworten sofort markiert. Er geht nur am Computer und einmal je
Postfach ([Anleitung](databroker-killer/references/gmail-labels.md#filter-einrichten-einmal-je-gmail-konto-am-computer)). Ohne ihn findet Claude die
Antworten, sobald du nach dem Stand fragst.

## So läuft es ab

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/postfach.svg#still">
  <img src="docs/assets/readme/postfach.svg" width="100%" alt="Jede Antwort wird sortiert. Mails bekommen in Gmail die Labels Wartet, Du bist dran oder Erledigt.">
</picture>
</p>

Jeder Antrag trägt eine Kennung wie `DABRO-DE-7K2MPA`. Darüber finden Antworten zurück, auch wenn die Firma aus einem
anderen System schreibt. In Gmail siehst du den Stand am Label:

| Label | Bedeutung |
|---|---|
| `Databroker/Wartet` | Gesendet, die Firma ist dran. |
| `Databroker/Du bist dran` | Du musst etwas entscheiden oder tun. |
| `Databroker/Beschwerde` | Beschwerde vorbereitet oder eingereicht. |
| `Databroker/Erledigt` | Ausdrücklich bestätigt oder keine Daten vorhanden. |

Das Label `Databroker` setzt der Filter sofort. Den Status setzt Claude, wenn der Skill läuft.

## Editionen

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/editionen.svg#still">
  <img src="docs/assets/readme/editionen.svg" width="100%" alt="Ein Ablauf, drei Editionen. Germany, Europe und US.">
</picture>
</p>

| Edition | Stand | Enthält |
|---|---|---|
| **Germany** | vollständig, erste echte Anträge verschickt, Antworten stehen aus | [Firmen](databroker-killer/editionen/de/firmen.md), [Briefe](databroker-killer/editionen/de/briefe.md), [Recht](databroker-killer/editionen/de/recht.md), [Behörden](databroker-killer/editionen/de/behoerden.md) |
| **Europe** | Grundstock | [Kontaktdatenbanken](databroker-killer/editionen/eu/kontaktdatenbanken.md) wie Apollo oder Lusha, englische Briefe |
| **US** | geplant | [Anleitung für neue Editionen](databroker-killer/references/neue-edition.md) |

Alle Editionen stecken in einem Skill. So gibt es jede Regel nur einmal, und Claude liest nur, was es gerade braucht.

## Aufbau des Repos

| Pfad | Inhalt |
|---|---|
| [`databroker-killer/`](databroker-killer) | Der Skill. Nur dieser Ordner kommt ins ZIP. |
| [`databroker-killer/SKILL.md`](databroker-killer/SKILL.md) | Ablauf und Grundregeln, für alle Länder gleich |
| [`databroker-killer/references/`](databroker-killer/references) | Labels, Antworten einordnen, neue Edition |
| [`databroker-killer/evals/`](databroker-killer/evals) | Testfälle mit erfundenem Postfach |
| [`docs/reviews.md`](docs/reviews.md) | Was geprüft wurde, was sich änderte, was offen ist |
| [`scripts/pruefen.py`](scripts/pruefen.py) | Prüft Verweise, Tabellen, Empfänger und Filter. [`test_pruefen.py`](scripts/test_pruefen.py) prüft den Prüfer mit eingebauten Fehlern. Beides läuft bei jedem Pull Request |
| [`scripts/grafiken.py`](scripts/grafiken.py) | Erzeugt die Grafiken dieser Seite, auf Deutsch und Englisch |
| [`AGENTS.md`](AGENTS.md) | Regeln für Claude, Codex und alle anderen, die hier mitarbeiten |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Mitmachen, zum Beispiel eine veraltete Adresse melden |
| [`SECURITY.md`](SECURITY.md) | Datenschutz und Sicherheit: Hinweise vertraulich geben |
| [`CHANGELOG.md`](CHANGELOG.md) | Was sich je Fassung ändert |

Anschrift, Namen und Antragsstand gehören nicht in dieses Repo. Der Skill führt keine eigene Statusdatei. Er liest den
Stand aus deinem Postfach und zeigt ihn im Chat.

## Verglichen mit anderen Projekten

Stand 31.12.2026. Gelesen wurden Quelltext und Anleitungen, installiert oder ausgeführt wurde nichts.

<details>
<summary><strong>Fünf Projekte, was übernommen wurde und was bewusst anders ist</strong></summary>

| Projekt | Arbeitsweise | Übernommen | Bewusst anders |
|---|---|---|---|
| [Drop It für Home Assistant](https://github.com/nadeo360/friedafetch-dropit) (MIT) | Integration mit eigenem Mailzugang, 802 Firmen im Standardlauf, mahnt selbst | Kennung im Betreff, Eingangsbestätigung zählt nicht als Antwort, Tageslimit | Kleine Wellen, Mahnung nur als Entwurf |
| [Unbroker](https://github.com/NousResearch/hermes-agent/tree/main/optional-skills/security/unbroker) | Agenten-Skill, bedient vor allem US-Formulare im Browser | Erst Zustimmung, fester Empfänger, erledigt nur mit Beleg, eine Sammelliste für Handarbeit, Sperre statt nur Löschung | Kein Browser, kein US-Schwerpunkt |
| [Delistd](https://github.com/drumandbytes/delistd) (MIT) | Eigenes Programm mit IMAP und großer geprüfter Firmenliste, Schwerpunkt EU | Prüfdatum und Quelle je Adresse, Echtheit von Antworten, Auskunfteien getrennt | Kein Programm, kein Mailpasswort |
| [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) (MIT) | Programm, verschickt und verfolgt Anträge massenhaft | Geprüfter deutscher Brief als Grundlage, Antworten auf Ausflüchte, Prüfdaten der Firmen | Keine Massensendung |
| [data-broker-opt-out-skill](https://github.com/ghostayame/data-broker-opt-out-skill) (MIT) | Claude-Skill mit Chrome und Mail, USA | Eine Freigabe für Text und vollständige Empfängerliste, vorher Gesendet prüfen | DSGVO statt US-Recht |

</details>

**Lohnt sich Handarbeit?** Consumer Reports hat 2024 bezahlte Löschdienste vier Monate lang getestet. Zusammen entfernten
sie 35 % der Einträge, Handarbeit 70 % innerhalb einer Woche
([Bericht](https://advocacy.consumerreports.org/press_release/consumer-reports-evaluation-of-people-search-site-removal-services-finds-that-they-are-largely-ineffective/)).
Getestet wurden US-Personensuchmaschinen, auf deutsche Adresshändler lässt sich das nicht direkt übertragen.

## Wenn etwas hakt

<details>
<summary><strong>Eine Antwort taucht nicht auf</strong></summary>

Such in Gmail selbst nach `in:spam DABRO`. Den Spamordner sieht der Connector nicht. Findest du etwas, klick nichts an und
schick Claude ein Bildschirmfoto mit der Absenderadresse. Claude sagt dir, ob du die Mail herausholen kannst. Antworten ohne Kennung findet Claude
über die Domain der Firma, sobald du nach dem Stand fragst.

</details>

<details>
<summary><strong>Eine Firma verlangt deinen Ausweis</strong></summary>

Schick ihn nicht gleich. Claude schreibt eine Antwort, die nach dem konkreten Grund fragt. Bei begründeten Zweifeln darf die
Firma mehr Angaben verlangen, dann entscheidest du.

</details>

<details>
<summary><strong>Eine Mail droht mit Eile oder verlangt Geld</strong></summary>

Nichts anklicken. Der Skill behandelt solche Mails als verdächtig, auch wenn deine Kennung darin steht.

</details>

## Grenzen

- Das ist keine Rechtsberatung.
- Von 48 Empfängern in Deutschland sind 45 auf einer Firmenseite bestätigt (Stand 01.01.2027), die übrigen sind in der
  Liste gekennzeichnet. Der Skill vergleicht jede Adresse vor dem Versand.
- Antworten ohne Kennung und ohne Firmennamen kann auch die Suche übersehen. Briefpost musst du selbst nachtragen.
- Nennt eine Firma nur ein Formular, schreibt Claude an die Adresse aus dem Impressum. Gibt es keine oder ist das Formular
  sicherer, füllst du es selbst aus. Claude sammelt diese Firmen auf einer Liste.
- Suche, Entwürfe, Versand und Labels sind an einem echten Gmail-Postfach erprobt, der Filter und echte Antworten von
  Firmen noch nicht.

## Quellen und Lizenzen

Firmen und Behörden stammen aus [datenanfragen/data](https://github.com/datenanfragen/data) (CC0), gegengeprüft mit
[Delistd](https://github.com/drumandbytes/delistd) und [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers).
Der deutsche Löschbrief ist eine eigene, gekürzte Fassung mit Ideen und einzelnen Formulierungen aus
[german-letter-review.md](https://github.com/gary23w/f-ck_data_brokers/blob/main/docs/german-letter-review.md). Die
Lizenztexte stehen in [THIRD-PARTY.md](databroker-killer/THIRD-PARTY.md). Alles Eigene in diesem Repo steht unter
der [MIT-Lizenz](LICENSE).

<p align="center">
  <a href="#editionen"><img src="https://img.shields.io/badge/Germany_Edition-cba6f7?style=flat-square" alt="Germany Edition"></a>
  <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview"><img src="https://img.shields.io/badge/Claude_Skill-89dceb?style=flat-square" alt="Claude Skill"></a>
  <a href="https://catppuccin.com/"><img src="https://img.shields.io/badge/Catppuccin_Mocha-f5c2e7?style=flat-square" alt="Catppuccin Mocha"></a>
</p>
