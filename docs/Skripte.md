# Vom Interview zur Auswertung und zum Plugin-Paket

[Zurück zur Projektseite](../README.de.md) · [Beispieldaten](../examples/leitern.json) · [Python-Skript](../reflexion/skills/reflexion/scripts/auswertung.py)

## Welche Datei übernimmt welche Aufgabe?

| Einstieg | Eingabe und Aufgabe | Ergebnis |
|---|---|---|
| [SKILL.md](../reflexion/skills/reflexion/SKILL.md) | Das Modell liest den Auftrag und die verlinkten Methoden. | Frage-Antwort-Baum mit Herkunft und Einordnung der Aussagen |
| [erhebung.md](../reflexion/skills/reflexion/references/erhebung.md) | Anlass, Unterschiede, angestrebte und vermiedene Folgen untersuchen | Zusammenhängende Aussagen je Person und Situation |
| [methode.md](../reflexion/skills/reflexion/references/methode.md) | Zu jeder Stufe nach dem Warum oder dem konkreteren Wie fragen | Hierarchie mit getrennten Antwortwegen |
| [analyse.md](../reflexion/skills/reflexion/references/analyse.md) | Verbindungen und Gegenbeispiele prüfen. Bei Interviews Sinneinheiten kodieren. | Begründete Essenz oder kodierte Interviewreihen für die quantitative Auswertung |
| [auswertung.py](../reflexion/skills/reflexion/scripts/auswertung.py) | Bereits kodierte Reihen zählen und Schwellen vergleichen | JSON mit Implikationsmatrix, Karten und Pfaden |

Für eine gewöhnliche Produktreflexion genügt der Skill. Das Python-Skript benötigt keine KI-Verbindung. Es kann weder Rohtexte interpretieren noch erkennen, ob eine Zeile aus einem Interview oder aus einer erfundenen Antwort stammt. Diese Prüfung erfolgt vor dem Aufruf.

## Das Beispiel nachrechnen

Alle Befehle beginnen im Stammverzeichnis des Repositorys. Python 3.10 oder neuer genügt für die Auswertung.

```sh
python3 reflexion/skills/reflexion/scripts/auswertung.py examples/leitern.json --basis direkt --schwellen 1 2
```

Die Datei enthält zwei abstrakte Testreihen für die Zählung. P1 umfasst ein Merkmal (A1), zwei Folgen (C1 und C2) und einen Wert (V1). P2 endet bei C2. Die Kennungen dienen ausschließlich dem Rechentest und stehen für keine behaupteten Motive.

| Beziehung | Direkt | Indirekt |
|---|---:|---:|
| A1 → C1 | 2 | 0 |
| C1 → C2 | 2 | 0 |
| C2 → V1 | 1 | 0 |
| A1 → C2 | 0 | 2 |
| C1 → V1 | 0 | 1 |
| A1 → V1 | 0 | 1 |
| **Summe** | **5** | **4** |

Bei Schwelle 1 bleiben alle drei direkten Verbindungen sichtbar. Über diese Kanten sind alle neun gezählten Beziehungen erreichbar. Bei Schwelle 2 entfällt die letzte Kante. Die beiden ersten Kanten erfassen vier direkte Nennungen und über den Zwischenknoten zwei indirekte. Die Abdeckung beträgt **6 von 9**. Der Wert verschwindet aus dem verbundenen Pfad, bleibt aber in der ursprünglichen Matrix erhalten.

## Datenformat und Rechenschritte

1. **Kodierung vor dem Aufruf.** Ordne jedem Code in `codes` die Ebene A, C oder V zu. Halte die genaue Definition jedes Codes und den Originalbeleg getrennt fest. Jede Zeile in `leitern` enthält eine pseudonyme Kennung `person` und die geordnete Liste `folge`. Nutze für mehrere Leitern derselben Person dieselbe Kennung. Entferne Namen und sensible Freitexte. Statt einer Datei akzeptiert die CLI `-` für die Standardeingabe.
2. **validate** prüft bekannte Codes, Reihenfolge und leere oder doppelte Einträge. Mehrere verschiedene Folgen auf derselben Ebene sind zulässig. Ein Rückweg der Wie-Prüfung gehört nicht rückwärts in die empirische Eingabereihe.
3. **count** betrachtet jedes geordnete Paar innerhalb einer Reihe. In `matrix` steht die Zeile für den Ausgangspunkt und die Spalte für das Ziel. Das Zahlenpaar bedeutet immer [direkt, indirekt]. Die Standardsumme über Nennungen kann durch mehrere Leitern derselben Person beeinflusst sein.
4. **analyse** bildet Zeilen- und Spaltensummen, zählt Leitern ohne abschließenden Wert und erstellt je Schwelle eine Karte. Die Schwellen sind positive ganze Zahlen. Ein niedriger Wert erhält seltene Zusammenhänge, ein hoher kann einen wichtigen Einzelfall verdecken.
5. **graph** berechnet die Erreichbarkeit zwischen den Codes. Ein Paar zählt für die Abdeckung einmal mit seinem gesamten Gewicht, auch wenn mehrere Wege dorthin führen. Bei fehlenden Beziehungen ist die Abdeckung unbestimmt. Bei einem Zyklus enthält die Karte `fehler`. Prüfe dann, ob derselbe Code in zwei verschiedenen Bedeutungen verwendet wurde.
6. **paths** verfolgt die möglichen Wege von A zu V. `exakte_leitern` zählt nur Eingabezeilen mit genau dieser vollständigen Reihenfolge. Null bedeutet, dass der Kartenpfad so in keiner ganzen Eingabezeile steht. Er kann trotzdem in einer längeren Leiter vorkommen. **write_json** schreibt die Pfade nacheinander. Bei dichten Karten können Laufzeit und Dateigröße exponentiell wachsen.

### Welche Option verändert was?

| Option | Wirkung |
|---|---|
| `--modus nennung` | Standard. Jede Erwähnung eines Paars in einer Leiter zählt. |
| `--modus person` | Pro Person und Paar höchstens eine Nennung. Sind beide Arten vorhanden, zählt die direkte. |
| `--modus person-typ` | Pro Person und Paar jede Art höchstens einmal. Die Summe beider Arten kann die Personenzahl übersteigen. |
| `--basis direkt` | Nur direkte Nennungen entscheiden, ob die Kante die Schwelle erreicht. |
| `--basis gesamt` | Standard. Direkte und indirekte Nennungen zählen zusammen. Eine gezeichnete Kante kann deshalb eine vermittelte Beziehung darstellen. |
| `--schwellen 1 2` | Berechnet zwei Karten aus derselben Matrix. Die Zahlen des Beispiels sind keine allgemeine Empfehlung. |

Optional enthält `karte` eine Liste belegter Codepaare für eine eigene Darstellung. Die Ausgabe `manuell` bewertet dieselbe Platzierung bei jeder Schwelle. Die [Auswertungsanleitung](../reflexion/skills/reflexion/references/analyse.md) erläutert die fünf Beziehungstypen, gemischte Stütze und die Grenzen einer Aggregation.

## Optionale Installation für Codex

Wer Reflexion in ChatGPT auswählt, kann direkt im Chat beginnen. Die folgenden Befehle gelten ausschließlich für die separate Installation aus diesem Repository mit der Codex CLI. Dafür benötigt Git Lesezugriff auf das Repository.

```sh
codex plugin marketplace add Stromdesigner/Reflexion-Means-End-Chain
codex plugin add reflexion@reflexion-plugins
codex plugin list
```

Prüfe die angezeigte Version und öffne eine neue Codex-Sitzung. Für Clients mit ZIP-Import stehen das [Plugin-Paket](../dist/Reflexion-1.1.5.zip) und die [Prüfsumme](../dist/SHA256SUMS) bereit.

## Paket bauen und prüfen

Für Entwicklung und Tests werden zusätzlich PyYAML und eine Codex CLI mit Plugin-Befehlen benötigt. In einer Python-Umgebung mit installierter CLI ausführen.

```sh
python3 -m pip install -r requirements-dev.txt
python3 build.py
python3 -m unittest discover -s tests -v
python3 tests/install.py
(cd dist && sha256sum -c SHA256SUMS)
```

- [build.py](../build.py) liest die Version aus [plugin.json](../reflexion/plugin.json) und packt alle Dateien unter `reflexion/`. Unveröffentlichte Daten, Testausgaben und Zugangsdaten gehören nicht dorthin. Ein erneuter Build überschreibt das gleichnamige ZIP und die Prüfsummendatei für die aktuelle Version.
- [test_package.py](../tests/test_package.py) prüft unter anderem die beiden Manifeste, die Lizenz, die erwarteten Archivdateien und die Verbindungen aus Stanfords Schaubild.
- [test_auswertung.py](../tests/test_auswertung.py) prüft die CLI anhand künstlicher Daten, darunter das oben nachgerechnete Beispiel, Zyklen und zusammengefügte Pfade.
- [install.py](../tests/install.py) kombiniert das ZIP mit dem [Marketplace-Eintrag](../.agents/plugins/marketplace.json), verwendet ein temporäres Codex-Profil und vergleicht alle installierten Dateien byteweise mit der Quelle. CLI-Ausgabe und Cachepfad können versionsabhängig sein.

Die Tests prüfen die technische Verarbeitung. Bei Änderungen am Gesprächsablauf zusätzlich [Praxisfälle](Pruefung-1.1.md) erneut ausführen und jeden Übergang am Ausgangsmaterial prüfen. Ein bestandener Pakettest bestätigt keine persönliche Motivation.
