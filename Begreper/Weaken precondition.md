---
aliases: [Wep, Wea, svekk forkrav, weaken assert, weaken precondition]
tags: [begrep, tema/05]
---
# Weaken precondition (Wep)

> [!abstract] Kort sagt
> Du kan erstatte et forkrav med et **svakere** (mer tolerant).
> $$\{pre_1\} \;\sqsubseteq\; \{pre_2\}$$
> **Bevisforpliktelse:** $pre_1 \Rightarrow pre_2$

## Intuisjon
Kunden lover å bare gi deg tall $\ge 30$. Koden din virker for alle tall $\ge 3$. Den virker selvsagt da også for dem $\ge 30$.

> [!example] Eksamen 2025
> Spes: $\{x \ge 30\}$. Kode: $\{x \ge 3\}$.
> $x \ge 30 \Rightarrow x \ge 3$ ✔ → Wep kan brukes.

> [!warning] Retningen
> Pilen går fra **spesifikasjonens** forkrav til **kodens** forkrav. Er kodens forkrav *sterkere*, er koden ikke korrekt.

## Se også
[[Strengthen postcondition]] · [[Precondition]]
