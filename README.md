# Reflexion – Means-End Chain

[All versions](plugins/README.md) · [ChatGPT / Codex](plugins/chatgpt/) · [Google Antigravity](plugins/antigravity/) · [Claude](plugins/claude/) · [Meta / Muse](plugins/meta/)

**English** · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Download v1.1.5](dist/Reflexion-1.1.5.zip) · [Current source license](LICENSE)

**What need might a product, a habit or a decision satisfy?** Reflexion is a plugin for ChatGPT. It uses Means-End Chain Theory and Stanford’s Why-How Laddering to explore how a choice could help someone achieve an outcome they value.

[**Deutsch**](README.de.md) · Bedürfnisanalyse, Kaufmotive und Selbstreflexion mit der Laddering-Methode.<br>
[**Русский**](README.ru.md) · Лэддеринг для анализа потребностей, мотивов выбора и саморефлексии.

> Why do some people eat one apple every day?

![Three hypotheses. Nutrition may support physical capability and autonomy. Daily repetition may strengthen self-discipline and self-determination. Taste may bring daily pleasure and enjoyment.](docs/assets/apple.svg)

[Read the full question and answer tree](#why-do-some-people-eat-an-apple-every-day) · [Explore the research methods](#method-and-limitations)

**Download the complete English example** as a [PDF](docs/assets/Reflexion-Apple.pdf), [PNG](docs/assets/Reflexion-Apple.png) or [scalable SVG](docs/assets/Reflexion-Apple.svg). Follow each branch from top to bottom. The right column shows how each answer connects back to the previous step.

## What you can explore

- **Customer needs and product discovery.** Start with a feature and a specific situation. Trace what the feature helps someone do and why that outcome matters to them.
- **Consumer behavior and market research.** Use a laddering interview to explore buying motives in the participant’s own words. Keep their answers separate from your hypotheses.
- **Self-reflection and decision making.** Explore several reasons for the same choice. A “how” question tests whether another action could meet the same need.

## How does a means-end chain work?

In qualitative user research, a **means-end chain** connects a product attribute to a consequence and then to a personal value. Asking “Why does that matter?” moves from a feature toward a need. Asking “How else could you meet that need?” tests which features are essential and which could be replaced. The tree keeps alternative explanations visible.

## Use Reflexion in ChatGPT

If Reflexion is available in your ChatGPT workspace, type `@`, select **Reflexion – Means-End Chain** and ask your question. You can start with just a topic or add details about the person and situation.

Reflexion builds each question on the previous answer. Follow one branch at a time to see why an outcome might matter and how someone could achieve it. The conclusion points back to the answers that support it. Reflexion labels unconfirmed motives as hypotheses. For an interview, ask it to wait for your answer after each question.

Reflexion is available on GitHub but isn't listed in the public ChatGPT directory. The GitHub release v1.1.5 shows the tree as text in the chat. The graphics linked above are downloads for the apple example only.

[Claude installation guide](plugins/claude/README.md) (German) for account-wide or local installation.

## Why do some people eat an apple every day?

### 1. Starting point

**A0:** A person eats one apple every day.

Three potentially meaningful attributes are the choice of fruit, the manageable quantity and the daily repetition.

### 2. Means-End Chain

```text
A0: Eating one apple every day.
└── F1 ↑ What does the person want to achieve?
    ├── A1: Eat healthily. [Hypothesis]
    │   ├── F2 ↑ Why eat healthily?
    │   │   └── A2: Maintain physical health. [Hypothesis]
    │   │       ├── F3 ↑ Why maintain physical health?
    │   │       │   └── A3: Remain physically capable. [Hypothesis]
    │   │       │       ├── F4 ↑ Why remain capable?
    │   │       │       │   └── A4: Live independently. [Hypothesis]
    │   │       │       │       ├── F5 ↑ Why live independently?
    │   │       │       │       │   └── A5: Determine one's own life.
    │   │       │       │       │       [Hypothesis: Autonomy]
    │   │       │       │       │       ├── Further why: Open.
    │   │       │       │       │       └── How? Live independently. ↩ A4
    │   │       │       │       └── How? Remain capable. ↩ A3
    │   │       │       └── How? Maintain physical health. ↩ A2
    │   │       └── How? Eat healthily. ↩ A1
    │   └── How? Eat fruit regularly. ↩ A0
    │
    ├── A6: Maintain a daily routine. [Hypothesis]
    │   ├── F6 ↑ Why maintain a daily routine?
    │   │   └── A7: Keep commitments to oneself. [Hypothesis]
    │   │       ├── F7 ↑ Why keep these commitments?
    │   │       │   └── A8: Experience self-discipline. [Hypothesis]
    │   │       │       ├── F8 ↑ Why experience self-discipline?
    │   │       │       │   └── A9: Feel in control of one's actions.
    │   │       │       │       [Hypothesis: Self-determination]
    │   │       │       │       ├── Further why: Open.
    │   │       │       │       └── How? Exercise self-discipline. ↩ A8
    │   │       │       └── How? Keep commitments. ↩ A7
    │   │       └── How? Maintain a daily routine. ↩ A6
    │   └── How? Repeat a manageable daily action. ↩ A0
    │
    └── A10: Enjoy the taste. [Hypothesis]
        ├── F9 ↑ Why enjoy the taste?
        │   └── A11: Experience a pleasant moment every day.
        │       [Hypothesis]
        │       ├── F10 ↑ Why experience pleasant moments?
        │       │   └── A12: Experience joy in everyday life.
        │       │       [Hypothesis: Enjoyment]
        │       │       ├── Further why: Open.
        │       │       └── How? Experience pleasant moments. ↩ A11
        │       └── How? Enjoy the taste. ↩ A10
        └── How? Eat an apple every day. ↩ A0
```

### 3. Needs hierarchy

| Attribute | Consequence | Underlying value |
|---|---|---|
| Nutrition | Physical capability | Autonomy |
| Daily repetition | Self-discipline | Self-determination |
| Taste | Daily pleasure | Enjoyment |

### 4. Essence

The apple is a means of satisfying a potentially deeper psychological need:

* **Hypothesis A5:** Autonomy through maintaining health.
* **Hypothesis A9:** Self-determination through maintaining discipline.
* **Hypothesis A12:** Enjoyment through experiencing daily pleasure.

Without individual responses, the actual underlying need cannot be determined.

## Method and limitations

[Reynolds and Gutman (1988)](https://doi.org/10.1080/00218499.1988.12467766) link attributes to consequences and values. [Stanford d.school, Why-How Laddering, p. 20](https://hci.stanford.edu/courses/cs147/2021/wi/readings/bootcamp_bootleg.pdf#page=23) explores progressively broader needs and their concrete expressions. Reflexion applies both methods in the language of your question.

A generated explanation cannot establish a person's actual motives or measure demand. When working with interviews, keep the participants' own statements separate from hypotheses suggested by Reflexion.

The plugin includes no analytics service. ChatGPT processes your inputs. Remove identifying details before sharing examples. To [report an issue](https://github.com/Stromdesigner/Reflexion-Means-End-Chain/issues), include the version, an anonymized prompt and the specific step where the reasoning fails.

You may use, modify and share this source for free. Keep all notices and the license. Derivatives must prominently credit Stromdesigner, link to the original and identify changes. Selling the plugin, derivatives or any copied parts is prohibited. Professional use and your own outputs are allowed. See [current terms](LICENSE).
