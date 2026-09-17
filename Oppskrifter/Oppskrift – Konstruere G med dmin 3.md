---
tags: [oppskrift, tema/12]
---
# Oppskrift – Konstruer $G$ med $d_{min}\ge 3$

**Brukes på:** eksamen 2021, 2022, 2024. Se [[Generator matrix]].

## Steg ($3\times 6$, altså $G = [I_3\mid A]$ med $A$ $3\times3$)
1. **Hver rad i $A$ må ha minst to 1-ere.** Grunn: $wt(e_i\cdot G) = 1 + wt(\text{rad } i\text{ i }A)\ge 3$.
2. **Alle rader i $A$ må være forskjellige.** Grunn: summen av to rader i $G$ har vekt $2 + wt(\text{rad}_i + \text{rad}_j)$, og $\text{rad}_i + \text{rad}_j = 0$ hvis de er like.
3. **Velg 3 forskjellige rader fra** $\{110, 101, 011, 111\}$.
4. **Verifiser:** list de 7 ikke-null kodeordene og vis at minste vekt er 3.
5. **Konkluder:** «Gruppekode ⇒ $d_{min}$ = min vekt = 3 ⇒ oppdager alle feil av vekt ≤ 2 og retter alle av vekt 1.»

> [!example] Et riktig svar
> $G = \begin{pmatrix}1&0&0&1&1&0\\0&1&0&0&1&1\\0&0&1&1&0&1\end{pmatrix}$
> Kodeord: $100110$ (3), $010011$ (3), $001101$ (3), $110101$ (4), $101011$ (4), $011110$ (4), $111000$ (3). Min = 3 ✔

> [!warning] Sjekk summen av alle tre rader
> Med radene $110, 101, 011$ blir $w = 111$: $111 + (110+101+011) = 111 + 000 = 111000$, vekt 3 – ok. Men kontroller alltid de 7 kodeordene; det er det sensor ser etter.
