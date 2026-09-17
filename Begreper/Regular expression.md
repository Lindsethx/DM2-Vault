---
aliases: [regulært uttrykk, regex, regulære uttrykk, regexp]
tags: [begrep, tema/04]
---
# Regular expression (regulært uttrykk)

> [!abstract] Kort sagt
> Et kompakt mønster som beskriver et [[Regular language|regulært språk]].

## Definisjon (rekursiv)
**Grunnelementer**
- $\emptyset$ – det tomme språket
- $\varepsilon$ – språket $\{\varepsilon\}$
- $a$ (for $a \in A$) – språket $\{a\}$

**Operatorer** (sterkest binding først)
1. $r^*$ – [[Kleene star|stjerne]]
2. $rs$ – [[Concatenation|konkatenering]]
3. $r \mid s$ – alternativ (union)

## Praktisk notasjon
- $[abc] = a|b|c$, $[0\text{-}9]$ = et siffer
- $r^+$, $r?$

> [!example] Eksempler
> | Regex | Språk |
> |---|---|
> | $(a\mid b)^*abb$ | strenger som slutter på abb |
> | $1(0\mid 1)^*0$ | binærstrenger som starter med 1 og slutter med 0 |
> | $(a\mid b)^*aa(a\mid b)^*$ | inneholder «aa» |
> | $[abc]^*c$ | alle strenger over $\{a,b,c\}$ som slutter på c (eksamen 2025) |

> [!example] Flyttall (øving 4)
> La $D = [0\text{-}9]$ og $E = [eE][+-]?D^+$:
> $$(D^+ \,.\, D^* \mid D^*\,.\,D^+)\,E? \;\mid\; D^+E$$
> Dekker «0.0», «.0», «0.», «3.14159», «1.0E1», «1E-1», «1.0e10».

## Se også
[[Thompson's construction]] (regex → NFA) · [[State elimination]] (NFA → regex)
