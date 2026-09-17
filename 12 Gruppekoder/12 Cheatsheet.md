---
tags: [cheatsheet, tema/12]
---
# 12 · Cheatsheet – Gruppekoder

## Gruppekode
Kodeord = undergruppe av $(\mathbb Z/2)^n$ (lukket under XOR, inneholder 0) ⇒ $d_{min}$ = min vekt ≠ 0

## Generatormatrise $G = [I_k\mid A]$ ($k\times n$)
- $E(w) = wG$ = sum av radene der $w_i = 1$
- Rad $i$ = $E(e_i)$ (sett $w_i = 1$)
- $d_{min}\ge 3$ for $k = 3$: rader i $A$ har ≥ 2 enere og er ulike

## Paritetssjekkmatrise $H = [A^T\mid I_{n-k}]$ ($(n-k)\times n$)
- $GH^T = 0$
- $r$ kodeord ⟺ $Hr^T = 0$

## Syndrom $S = Hr^T$
- = sum av kolonnene i $H$ der $r_i = 1$ (mod 2)
- $r = c + e$ ⇒ $S = He^T$
- Feil i bit $i$ ⇒ $S$ = kolonne $i$

## Oppdage / rette 1-bits-feil

| kolonner i $H$ | oppdage | rette |
|---|---|---|
| en er 0 | ✘ | ✘ |
| alle ≠ 0, to like | ✔ | ✘ |
| alle ≠ 0, alle ulike | ✔ | ✔ |

## Sideklasseledere
- Antall sideklasser $= 2^{n-k}$ = antall syndromer (Lagrange)
- Leder = element med minst vekt
- Dekod: $c = r + \text{leder}(S)$
- Rette alle 1-bits-feil krever $2^{n-k}\ge n+1$

## Casio
Mat A = meldinger (rader) · Mat B = $G$ · `Mat A × Mat B` · Mat C = $H$, Mat D = $r$ (kolonne) · `Mat C × Mat D` · les mod 2
