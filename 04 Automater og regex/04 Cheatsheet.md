---
tags: [cheatsheet, tema/04]
---
# 4 · Cheatsheet – Automater og regex

## Regex

| | Språk |
|---|---|
| $\emptyset$ | ingen strenger |
| $\varepsilon$ | $\{\varepsilon\}$ |
| $a$ | $\{a\}$ |
| $r\mid s$ | union |
| $rs$ | konkatenering |
| $r^*$ / $r^+$ / $r?$ | 0+ / 1+ / 0–1 |

Presedens: $^*$ > konkatenering > $|$

**Forenklinger:** $\varepsilon r = r$ · $r^+|\varepsilon = r^*$ · $a^+b|b = a^*b$ · $(a^*b)^*a^* = (a|b)^*$ · $rr^* = r^+$

## NFA vs DFA
- NFA: $T: S\times(A\cup\{\varepsilon\})\to\mathcal P(S)$
- DFA: $T: S\times A\to S$

## Thompson (regex → NFA)
$r|s$: ε-forgrening · $rs$: kjede · $r^*$: ε tilbake + ε forbi

## Subset construction (NFA → DFA)
1. Start $= \varepsilon\text{-cl}(s)$
2. $T(Q,a) = \varepsilon\text{-cl}(\text{move}(Q,a))$
3. Slutt ⟺ inneholder NFA-slutt (høyest prioritet vinner)

## Minimering
$P_0$ = {ikke-slutt} + {én per slutt-type}. Splitt hvis et tegn fører til ulike grupper. Stopp når stabilt.

## State elimination (NFA → regex)
1. $ini\xrightarrow\varepsilon$ start, slutt $\xrightarrow\varepsilon acc$
2. Fjern $X$: $R_{pq}\ |\ R_{pX}(R_{XX})^*R_{Xq}$ for alle par
3. Til bare $ini\to acc$

## Grammatikk ↔ NFA

| Grammatikk | NFA |
|---|---|
| $A\to tB$ | $A\xrightarrow tB$ |
| $A\to B$ | $A\xrightarrow\varepsilon B$ |
| $A\to\varepsilon$ | $A$ slutt |
| $A\to t$ | $A\xrightarrow t$ ny slutt |
