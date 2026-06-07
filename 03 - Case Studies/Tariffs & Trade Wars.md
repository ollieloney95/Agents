---
title: Case Study — Tariffs & Trade Wars
tags: [case-study, economics, trade]
status: in-progress
chapter: 1
concepts: [comparative-advantage, emergence, heterogeneity]
---

# Case Study — Tariffs & Trade Wars

## The Real-World Phenomenon

Free trade is supposed to benefit everyone through comparative advantage — even if one country is better at producing everything, both countries gain by specialising. But in practice, trade wars keep happening, industries demand protection, and subsidies distort everything. When *is* a tariff actually justified?

---

## The Agents

| Agent | Goal / Motivation | Key properties |
|---|---|---|
| Citizen | Maximise wealth and consumption | Skills (variable), wealth, job, demand for goods |
| Country | Aggregate of its citizens | Natural resources, citizen population |

**Citizen schema (from original notes):**
```
Citizen:
  Skills:
    skill1: [value]
    skill2: [value]
  Wealth: 100
  Job: [assigned based on skills + market]
  Demands:
    product1: 0.1 × Wealth
    product2: …
```

**Country schema:**
```
Country:
  Natural resources:
    resource1: [amount]
    resource2: [amount]
  Citizens: [list of citizens]
```

---

## The Rules

- Each citizen produces goods based on their skills and the country's natural resources
- Citizens trade across countries when prices make it beneficial
- Demand curve: consumption of a product = 0.1 × wealth (linear, as a starting point)
- Without tariffs: free trade. With tariffs: a tax applied at the border on imported goods
- With subsidies: one country's government supplements production costs

---

## What Emerges

- **Free trade baseline:** comparative advantage emerges — countries naturally specialise in goods where their citizens have relative advantages
- **Subsidy case:** distortions appear — the subsidised country out-competes even more efficient producers
- **Tariff response:** counter-tariffs may help or hurt depending on elasticity and retaliation dynamics

---

## The Surprising Insight

*To develop.* The standard argument says tariffs always reduce total welfare. The ABM can test: is there a scenario (e.g. one country subsidising) where targeted tariffs restore a more efficient outcome? This is the "second-best" argument in trade economics — the model can make it visceral.

---

## Open Questions

- What's the right visualisation for a general reader? (Wealth distributions? Trade flow diagrams?)
- Does the model need to be described in the book, or just its results?
- How do we introduce comparative advantage intuitively before the model?
- What historical case study to open with? (US-China trade war? Corn Laws?)

---

## Related

- [[02 - Concepts/Key ABM Concepts#Comparative Advantage|Comparative Advantage]]
- [[02 - Concepts/Key ABM Concepts#Emergence|Emergence]]
- [[00 - Book Overview/Book Structure#Chapter 1|Book Structure → Chapter 1]]
