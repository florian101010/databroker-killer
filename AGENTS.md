# AGENTS.md

Regeln für alle, die an diesem Repo arbeiten (`CLAUDE.md` ist ein Symlink auf diese Datei). Was der Skill tut, steht im
[README](README.md), der Verlauf der Prüfungen in [docs/reviews.md](docs/reviews.md).

## Feste Regeln

- **Keine persönlichen Daten.** Keine echten Namen, Anschriften, Mailadressen oder Antragsstände von Personen, auch nicht in
  Tests, Commits oder PRs. Testfälle verwenden erfundene Angaben.
- **Nichts verschicken.** Bei der Arbeit am Repo keine Mails, Entwürfe oder Labels in einem echten Postfach anlegen.
- **„Kein Versand ohne Ja“ nie lockern.** Das gilt auch für Mahnungen, geplante Läufe und Beschwerden.
- **Nur per Branch und Pull Request.** Die Betreuung des Repos mergt, Agenten nie. Conventional Commits.

## Beim Ändern

1. Vor größeren Änderungen am Skill die aktuelle Anthropic-Doku lesen, nicht aus dem Gedächtnis arbeiten:
   [Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) und
   [Skills in Claude Code](https://code.claude.com/docs/en/skills).
2. Jede Regel steht an genau einer Stelle. Gemeinsames gehört in `SKILL.md` oder `references/`, Landesrecht in
   `editionen/<land>/`.
3. Neue Adresse nur mit Quelle und Datum. Rechtsaussagen nur mit Fundstelle.
4. `python3 scripts/pruefen.py` muss „Alles in Ordnung“ melden. Wer das Prüfskript ändert, lässt auch
   `python3 scripts/test_pruefen.py` laufen. Beides läuft auch bei jedem Pull Request (`.github/workflows/pruefen.yml`). Workflows laufen nur auf
   GitHubs eigenen Runnern (`ubuntu-latest`), nie auf selbst gehosteten: In einem öffentlichen Repo könnte sonst ein
   fremder Pull Request dort Code ausführen.
5. Grafiken nie von Hand ändern, sondern `scripts/grafiken.py` anpassen und ausführen. Das Vorschaubild `docs/assets/social-preview.png` danach
   aus der gleichnamigen SVG in Chromium mit reduzierter Bewegung als Screenshot in 1280 x 640 erzeugen.
6. Ändert sich das Verhalten, den passenden Testfall in `databroker-killer/evals/` mit einem frischen Claude laufen lassen
   und das Ergebnis in `docs/reviews.md` festhalten.
7. `README.md`, `README.en.md` und `CHANGELOG.md` im selben Zug nachziehen. Beide READMEs sagen dasselbe, Texte in
   Grafiken stehen auf Englisch in `ENGLISCH` in `scripts/grafiken.py`.
8. Neue Fassung: Im Changelog „Unveröffentlicht“ in Nummer und Datum umbenennen, mergen lassen, dann setzt die Betreuung den Tag
   `vX.Y.Z`. Der Workflow `release.yml` baut daraus das ZIP ohne Testfälle.
