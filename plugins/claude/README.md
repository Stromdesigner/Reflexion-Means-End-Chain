# Reflexion – Means-End Chain (Claude-Plugin)

Variante des Plugins **Reflexion – Means-End Chain** (`v1.1.5`) für Claude Code und die Claude-App.

## Enthaltene Bestandteile

Alle Dateien dieses Plugins liegen gebündelt in diesem Ordner:

- `.claude-plugin/plugin.json` – Plugin-Metadaten
- `.claude-plugin/marketplace.json` – Katalogeintrag für die Installation
- `skills/reflexion/SKILL.md` – Haupt-Skill (`reflexion`)
- `skills/reflexion/references/` – Methodik- und Analyse-Referenzen (`analyse.md`, `erhebung.md`, `methode.md`)
- `skills/reflexion/scripts/auswertung.py` – Auswertungsskript, benötigt Python 3
- `LICENSE` – Stromdesigner-Creator-Lizenz
- `README.md` – Diese Anleitung

## Installation

### Wo soll das Plugin funktionieren?

Frage vor der Installation ausdrücklich: „Soll das Plugin überall in deinem Konto verfügbar sein, auch im Chat und auf dem Handy, oder nur auf diesem Computer?“ Installiere nicht ungefragt nur lokal. Sage am Ende, wo das Plugin verfügbar ist.

- **Überall:** Das Plugin wird im Konto gespeichert. Es gilt dann im Web, in der App, auf dem Handy und in Claude Code.
- **Nur auf diesem Computer:** Das Plugin wird lokal in Claude Code installiert. Im Chat und auf dem Handy erscheint es dann nicht.

### Überall im Konto

**Mit Claude Code:** Das Programm lädt den Ordner `plugins/claude` herunter, erstellt eine Kopie ohne die Datei `.claude-plugin/marketplace.json` und speichert diese Kopie mit dem Werkzeug `SavePlugin` im Konto. Mit der Datei lehnt das Werkzeug den Ordner ab.

**Von Hand:** Dieselbe Kopie als ZIP-Datei packen. Auf der [Plugin-Seite von Claude](https://claude.ai/customize/plugins) **Add** und dann **Upload plugin** wählen.

Danach einen neuen Chat beginnen. Spätere Änderungen auf GitHub kommen nicht automatisch im Konto an. Für ein Update die neue Version erneut speichern.

### Nur auf diesem Computer

```bash
claude plugin marketplace add https://raw.githubusercontent.com/Stromdesigner/Reflexion-Means-End-Chain/main/plugins/claude/.claude-plugin/marketplace.json
```

```bash
claude plugin install reflexion@stromdesigner-reflexion
```

Zum Ausprobieren ohne Installation im Hauptordner des Repositorys starten:

```bash
claude --plugin-dir ./plugins/claude
```

## Verwendung

Die Plattform wählt den Skill bei passenden Fragen selbst aus. Gezielt startest du ihn mit `/reflexion:reflexion`, zum Beispiel:

```text
/reflexion:reflexion Reflektiere, warum ich vor jeder Entscheidung weitere Informationen suche.
```

- „Analysiere mit Means-End Chain, warum Kunden dieses Produkt kaufen.“
- „Führe mit mir ein Interview dazu, warum ich Puffer einplane.“

## Änderungen gegenüber dem Original

Diese Bearbeitung basiert auf Reflexion-Means-End-Chain von Stromdesigner (https://github.com/Stromdesigner/Reflexion-Means-End-Chain). Geändert wurde:

- Plugin-Metadaten und Beschreibung für die automatische Auswahl
- Neuer Abschnitt „Arbeitsweise“ in `SKILL.md` zu Referenzen, Interview, persönlichen Angaben, Ausgabe und Skriptaufruf

Die Methode in `SKILL.md`, die drei Referenzen und das Skript sind unverändert übernommen.

Quelle: https://github.com/Stromdesigner/Reflexion-Means-End-Chain
