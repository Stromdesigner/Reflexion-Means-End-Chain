# Reflexion – Means-End Chain

[Alle Varianten](plugins/README.md) · [ChatGPT / Codex](plugins/chatgpt/) · [Google Antigravity](plugins/antigravity/) · [Claude](plugins/claude/) · [Meta / Muse](plugins/meta/)

*Bedürfnisanalyse mit der Means-End Chain Theory, der Laddering-Methode nach Reynolds und Gutman und dem Why-How Laddering der Stanford University.*

[English](README.md) · **Deutsch** · [Русский](README.ru.md) · [Version 1.1.5 herunterladen](dist/Reflexion-1.1.5.zip) · [Lizenz des Quellstands](LICENSE)

**Welches innere Bedürfnis steckt hinter einer Entscheidung?** Reflexion hilft dir in ChatGPT zu verstehen, was Menschen mit einem Produkt, einer Dienstleistung oder einer Handlung erreichen möchten. Du kannst die Perspektive anderer Menschen untersuchen oder dein eigenes Handeln reflektieren.

## Wofür eignet sich Reflexion?

In der **Marktforschung** kannst du Kaufmotive in einem Laddering-Interview untersuchen. In der **Produktentwicklung** hilft dir der Fragenbaum, ein Produktmerkmal mit seinem Nutzen und dem dahinterliegenden Kundenbedürfnis zu verbinden. Für die **Selbstreflexion** kannst du einer Gewohnheit oder Entscheidung nachgehen und mehrere mögliche Beweggründe vergleichen.

## Reflexion in ChatGPT verwenden

Wenn Reflexion in deinem ChatGPT-Arbeitsbereich verfügbar ist, tippe `@` ins Nachrichtenfeld und wähle **Reflexion – Means-End Chain** aus. Schreib dein Thema direkt dahinter und sende die Nachricht. Du kannst mit dem Thema allein beginnen. Wenn du weißt, für wen und in welcher Situation es wichtig ist, ergänze diese Angaben.

> @Reflexion Untersuche [Thema] aus Sicht von [Person oder Gruppe] in [Situation]. Stütze dich auf [Beobachtungen oder Aussagen]. Welches innere Bedürfnis könnte dabei erfüllt werden?

Reflexion entwickelt jede Frage aus der vorherigen Antwort. Mit „Warum?“ geht es vom konkreten Nutzen zum dahinterliegenden Bedürfnis. Mit „Wie?“ prüft es den Weg zurück und sucht nach anderen Möglichkeiten, dasselbe Bedürfnis zu erfüllen. Im Baum steht jede Antwort unter ihrer Frage. Du kannst einen Zweig bis zum Ende lesen, bevor der nächste beginnt. Am Schluss steht die Essenz. Wo Angaben fehlen, kennzeichnet Reflexion Hypothesen und offene Fragen. Für ein Gespräch mit eigenen Antworten kannst du ausdrücklich ein Interview anfordern.

Reflexion ist auf GitHub öffentlich verfügbar. Im öffentlichen ChatGPT-Verzeichnis ist es derzeit nicht gelistet. Die GitHub-Version 1.1.5 gibt den Baum als Text im Chat aus. Die hier verlinkten Grafiken gehören zum englischen Apfelbeispiel.

[Installation für Claude](plugins/claude/README.md) im gesamten Konto oder lokal auf einem Computer.

## Warum essen manche Menschen jeden Tag einen Apfel?

Das [englische Beispiel](README.md#why-do-some-people-eat-an-apple-every-day) gibt es als vollständige Grafik mit Fragen und Antworten im [PDF-Format](docs/assets/Reflexion-Apple.pdf), als [PNG](docs/assets/Reflexion-Apple.png) oder als [SVG](docs/assets/Reflexion-Apple.svg). Die deutsche Reflexion unten untersucht weitere mögliche Motive.

### 1. Ausgangspunkt

**A0** Manche Menschen essen jeden Tag einen Apfel.

Zwei Merkmale sind für die Reflexion relevant.

- **Der Apfel** – Warum gerade dieses Lebensmittel?
- **Die tägliche Wiederholung** – Warum regelmäßig statt gelegentlich?

Da keine konkreten Personen befragt wurden, sind sämtliche nachfolgenden Motive und ihre Verbindungen **Hypothesen**.

### 2. Frage-Antwort-Baum

```text
A0: Jeden Tag einen Apfel essen.
└── F1 ↑ Wozu essen sie jeden Tag einen Apfel?
    ├── A1a: Sie möchten sich gesund ernähren.
    │   │   Hypothese: Der Apfel liefert Nährstoffe.
    │   ├── F2 ↑ Warum möchten sie sich gesund ernähren?
    │   │   └── A2: Sie möchten gesund bleiben.
    │   │       │   Hypothese: Ernährung kann dazu beitragen.
    │   │       ├── F3 ↑ Warum möchten sie gesund bleiben?
    │   │       │   ├── A3a: Sie möchten körperlich leistungsfähig bleiben.
    │   │       │   │   │   Hypothese: Gesundheit ermöglicht körperliche Aktivität.
    │   │       │   │   └── F4 ↑ Warum möchten sie leistungsfähig bleiben?
    │   │       │   │       └── A4: Sie möchten ihr Leben selbstbestimmt
    │   │       │   │           │   gestalten.
    │   │       │   │           │   Hypothese: Körperliche Fähigkeiten erhalten
    │   │       │   │           │   Handlungsmöglichkeiten.
    │   │       │   │           ├── F5 ↑ Warum Selbstbestimmung?
    │   │       │   │           │       Offen: Ein höheres Anliegen ist nicht
    │   │       │   │           │       konkret ableitbar.
    │   │       │   │           └── F6 ↓ Wie Selbstbestimmung erhalten?
    │   │       │   │                   Körperlich leistungsfähig bleiben. ↩ A3a
    │   │       │   └── A3b: Sie möchten Krankheiten und körperliches Leiden
    │   │       │       │   vermeiden.
    │   │       │       │   Hypothese: Gesundheit schützt vor bestimmten
    │   │       │       │   Belastungen.
    │   │       │       └── F7 ↑ Warum Leiden vermeiden?
    │   │       │           └── A5: Sie möchten sich körperlich sicher und
    │   │       │               │   unversehrt fühlen.
    │   │       │               │   Hypothese: Die Vermeidung von Leiden dient dem
    │   │       │               │   Selbstschutz.
    │   │       │               ├── F8 ↑ Warum Unversehrtheit?
    │   │       │               │       Offen: Keine spezifischere höhere Erklärung
    │   │       │               │       vorhanden.
    │   │       │               └── F9 ↓ Wie Unversehrtheit bewahren?
    │   │       │                       Krankheiten und Leiden vermeiden. ↩ A3b
    │   │       └── F10 ↓ Wie gesund bleiben?
    │   │               Sich gesund ernähren. ↩ A1a
    │   └── F11 ↓ Wie sich gesund ernähren?
    │           Regelmäßig Obst essen, beispielsweise täglich einen Apfel. ↩ A0
    ├── A1b: Sie möchten regelmäßig Genuss erleben.
    │   │   Hypothese: Der Apfel schmeckt ihnen.
    │   └── F12 ↑ Warum möchten sie Genuss erleben?
    │       └── A6: Sie möchten sich im Alltag wohlfühlen.
    │           │   Hypothese: Angenehme Sinneserfahrungen können zum Wohlbefinden
    │           │   beitragen.
    │           └── F13 ↑ Warum möchten sie sich wohlfühlen?
    │               └── A7: Sie möchten Lebensfreude erleben.
    │                   │   Hypothese: Angenehme Alltagserlebnisse können das Leben
    │                   │   bereichern.
    │                   ├── F14 ↑ Warum Lebensfreude erleben?
    │                   │       Offen: Weitere Abstraktion würde keinen neuen
    │                   │       Erklärungsgehalt liefern.
    │                   └── F15 ↓ Wie Lebensfreude erleben?
    │                           Wohlbefinden durch Genuss. ↩ A6, A1b
    └── A1c: Sie möchten eine verlässliche Ernährungsroutine einhalten.
        │   Hypothese: Tägliche Wiederholung erleichtert die Gewohnheitsbildung.
        └── F16 ↑ Warum eine verlässliche Routine?
            └── A8: Sie möchten weniger Entscheidungen über ihre Ernährung
                │   treffen müssen.
                │   Hypothese: Routinen reduzieren den täglichen
                │   Entscheidungsaufwand.
                └── F17 ↑ Warum weniger Entscheidungen?
                    └── A9: Sie möchten sich mental entlasten.
                        │   Hypothese: Weniger Entscheidungen können geistigen
                        │   Aufwand reduzieren.
                        └── F18 ↑ Warum mentale Entlastung?
                            └── A10: Sie möchten innere Ruhe erleben.
                                │   Hypothese: Geringerer Aufwand kann Anspannung
                                │   reduzieren.
                                ├── F19 ↑ Warum innere Ruhe?
                                │       Offen: Weitere Vertiefung erfordert
                                │       persönliche Angaben.
                                └── F20 ↓ Wie innere Ruhe erreichen?
                                        Mentale Entlastung durch weniger
                                        Entscheidungen und verlässliche Routinen.
                                        ↩ A9, A8, A1c, A0
```

### 3. Bedürfnishierarchie

- **Übergeordnete Bedürfnisse (V)** – Selbstbestimmung, körperliche Unversehrtheit, Lebensfreude und innere Ruhe
- **Angestrebte Folgen (C)** – Gesundheit, Wohlbefinden und mentale Entlastung
- **Unmittelbare Bedürfnisse (C)** – Gesunde Ernährung, Genuss und Routine
- **Konkrete Handlung (A)** – Jeden Tag einen Apfel essen

Der Apfel ist bei keinem dieser Bedürfnisse zwingend erforderlich. Er stellt ein konkretes Mittel zu ihrer möglichen Befriedigung dar.

### 4. Essenz

- **Hypothese – Selbstbestimmung** Durch gesunde Ernährung die Gesundheit und damit die eigene Handlungsfähigkeit erhalten (A1a–A4).
- **Hypothese – Selbstschutz** Krankheiten und körperliches Leiden vermeiden (A1a–A5).
- **Hypothese – Lebensfreude** Durch regelmäßigen Genuss das eigene Wohlbefinden steigern (A1b–A7).
- **Hypothese – Innere Ruhe** Durch eine feste Gewohnheit den täglichen Entscheidungsaufwand reduzieren (A1c–A10).

Welches Bedürfnis tatsächlich ausschlaggebend ist, lässt sich allein aus der Handlung nicht bestimmen.

## Wie die Auswertung funktioniert

1. [Reynolds und Gutman](reflexion/skills/reflexion/references/erhebung.md) verbinden Merkmale, wahrgenommene Folgen und persönliche Werte. Ein Merkmal allein belegt kein Motiv.
2. [Stanford Why-How Laddering](reflexion/skills/reflexion/references/methode.md) verfolgt ein Bedürfnis mit Warum-Fragen nach oben. Wie-Fragen zeigen konkrete Ausprägungen und alternative Wege.
3. Reflexion antwortet in der Sprache deiner Frage und unterscheidet Angaben, Ableitungen und Hypothesen. Es zeigt die vollständige Kette und begründet, wo jeder Zweig endet. Es gibt keine feste Zahl an Fragen.
4. Bei Interviews bleiben die Aussagen der Befragten und die von Reflexion entwickelten Hypothesen getrennt.

Die Methode ist eine Übertragung auf Sprachmodelle. Sie liefert keine psychologische Diagnose und keine repräsentative Marktstudie. Das Plugin erhebt keine eigene Nutzungsstatistik. ChatGPT verarbeitet deine Eingaben. Entferne persönliche und vertrauliche Angaben vor der Analyse.

## Quellen und Nachweise

- Reynolds & Gutman (1988), [Laddering Theory, Method, Analysis, and Interpretation](https://doi.org/10.1080/00218499.1988.12467766).
- Stanford d.school, [Bootcamp Bootleg, Why-How Laddering, S. 20](https://hci.stanford.edu/courses/cs147/2021/wi/readings/bootcamp_bootleg.pdf#page=23).
- [Quellenanalyse](docs/Quellenanalyse.md) · [Methodenprüfung und vollständige Beispiele aus 1.1.0](docs/Pruefung-1.1.md) · [Tests der ersten Version](docs/Tests.md)

## Feedback und Lizenz

Ein hilfreicher [Fehlerbericht](https://github.com/Stromdesigner/Reflexion-Means-End-Chain/issues) enthält die Version, eine anonymisierte Eingabe, die betreffende Frage und Antwort und den Grund, weshalb die Verbindung nicht trägt. Bitte keine Kundendaten oder vollständigen vertraulichen Interviews hochladen.

Kostenlose Nutzung, Anpassung und kostenlose Weitergabe sind erlaubt. Unveränderte Kopien behalten die Lizenz und Hinweise. Bearbeitungen müssen Original, Stromdesigner, Quelllink und Änderungen sichtbar nennen. Der Verkauf des Plugins, von Bearbeitungen und übernommenen Teilen ist verboten. Berufliche Nutzung und eigene Ergebnisse bleiben frei. Siehe [Lizenz](LICENSE).
