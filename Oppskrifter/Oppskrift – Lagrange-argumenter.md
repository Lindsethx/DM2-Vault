---
tags: [oppskrift, tema/10]
---
# Oppskrift – Lagrange-argumenter

**Brukes på:** eksamen oppg. 10 (hvert år). Se [[Lagrange's theorem]].

## Verktøy
1. $|H|$ deler $|G|$.
2. $|g|$ deler $|G|$.
3. $|G|$ primtall ⇒ syklisk, ingen ekte ikke-trivielle undergrupper.
4. $[G:H] = |G|/|H|$.

## Spørsmålstyper

| Spørsmål | Metode |
|---|---|
| «Mulige ordener for $H$?» | List **alle divisorer** av $\lvert G\rvert$ |
| «Orden til $H$ når $a<\lvert H\rvert<b$?» | Divisorer i intervallet |
| «Finnes element av orden $d$?» | $d\nmid\lvert G\rvert$ → nei |
| «Er $\lvert G\rvert$ partall?» | Finn undergruppe av orden 2, f.eks. $\{e,g\}$ med $g^2 = e$ |
| «Må $\lvert G\rvert\ge X$?» | Sant → Lagrange-bevis. Usant → moteksempel (ofte $\mathbb{Z}/n$) |
| «Maksimal indeks?» | Minste ikke-trivielle undergruppe |

> [!example] Øving 9: $P_{55}$ har ingen element av orden 3
> $|P_{55}| = \varphi(55) = 40$. $3\nmid 40$ → ingen element av orden 3.

> [!example] Divisorer av 210 = $2\cdot3\cdot5\cdot7$ mellom 70 og 210
> $2\cdot 5\cdot 7 = 70$ (ikke strengt større), $3\cdot5\cdot7 = 105$ ✔, $2\cdot3\cdot 5\cdot 7 = 210$ (ikke strengt mindre). Svar: 105.

> [!casio] Finn divisorer raskt
> TABLE: $Y_1 = $ `MOD(210,X)`, X = 1..210. Radene med 0 er divisorene.
