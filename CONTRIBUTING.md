# Mitmachen

Danke, dass du helfen willst. Am wertvollsten sind aktuelle Adressen, denn Datenhändler ziehen um und benennen sich um.

**Keine persönlichen Daten.** Issues, Commits und Pull Requests sind öffentlich. Bitte keine echten Namen, Anschriften,
Kennungen oder Antworten aus deinem Postfach. Beispiele heißen hier Erika Mustermann.

## Was du beitragen kannst

| Beitrag | Weg |
|---|---|
| Adresse veraltet, Firma fehlt | [Issue „Adresse“](https://github.com/florian101010/databroker-killer/issues/new?template=adresse.yml) mit Link auf die Seite der Firma |
| Claude macht etwas falsch | [Issue „Fehler“](https://github.com/florian101010/databroker-killer/issues/new?template=fehler.yml) |
| Neues Land | [Anleitung für Editionen](databroker-killer/references/neue-edition.md), vorher kurz ein Issue |
| Hinweis zu Datenschutz oder Sicherheit | [Vertraulich melden](SECURITY.md), nicht öffentlich |

## Eine Änderung einreichen

1. Repo forken und einen Branch anlegen.
2. Ändern. Die Regeln für Skill, Quellen und Tests stehen in [AGENTS.md](AGENTS.md) und gelten für Menschen genauso.
3. Prüfen, ohne Installation, nur mit Python 3:
   ```
   python3 scripts/pruefen.py
   python3 scripts/test_pruefen.py
   ```
4. Pull Request öffnen. Commits folgen [Conventional Commits](https://www.conventionalcommits.org/de/v1.0.0/), zum
   Beispiel `fix(de): Adresse von Beispiel GmbH aktualisiert`.

Dein Beitrag steht unter der [MIT-Lizenz](LICENSE).
