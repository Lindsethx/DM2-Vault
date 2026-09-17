---
aliases: [delelighet, deler, "a | b", divides, går opp i, multiplum, faktor]
tags: [begrep, tema/02]
---
# Divisibility ($a \mid b$)

> [!abstract] Kort sagt
> $a \mid b$ («$a$ deler $b$») betyr at det finnes et heltall $n$ med $a \cdot n = b$.

$$a \mid b \iff \exists n \in \mathbb{Z}: a\cdot n = b$$

## Nyttige regler
- $a \mid a$ (ta $n = 1$) → [[Reflexive|refleksiv]]
- $a \mid b \land b \mid c \Rightarrow a \mid c$ → [[Transitive|transitiv]]
- $a \mid b \land a \mid c \Rightarrow a \mid (bx + cy)$ for alle heltall $x,y$
- $a \mid 0$ for alle $a$ (fordi $a \cdot 0 = 0$), men $0 \mid b$ bare for $b = 0$

> [!warning] Pass på 0
> Eksamen 2024 oppg. 6: «deler»-relasjonen på $\mathbb{N}$ er en [[Partial order|partiell ordning]] – men i antisymmetri-beviset må du ta tilfellet $b=0$ separat, fordi du ikke kan dele på 0.

## Raske delelighetstester
- 2: siste siffer partall
- 3: tverrsum delelig med 3
- 5: slutter på 0 eller 5
- 9: tverrsum delelig med 9

## Se også
[[GCD]] · [[Prime number]] · [[Congruence modulo n]]
