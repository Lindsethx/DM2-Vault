---
aliases: [generatormatrise, G, G = [I|A], generator matrices]
tags: [begrep, tema/12]
---
# Generator matrix $G$

> [!abstract] Kort sagt
> En $k\times n$-matrise med $E(w) = w\cdot G \pmod 2$. På standardform $G = [I_k\mid A]$: de første $k$ bitsene er meldingen, de siste $n-k$ er sjekkbits.

## Lese kodeord
$w\cdot G$ = **summen av radene** i $G$ der $w$ har 1.

> [!example] Eksamen 2025
> $G = \begin{pmatrix}1&0&0&1&1&0\\0&1&0&0&0&1\\0&0&1&1&1&1\end{pmatrix}$
> $[011]\cdot G$ = rad 2 + rad 3 = $010001 + 001111 = 011110$

## Fra kodingsformel til $G$ (eksamen 2022)
$w_4 = w_1 + w_2$, $w_5 = w_1 + w_3$, $w_6 = w_1 + w_2 + w_3$.
Rad $i$ = $E(e_i)$: sett $w_i = 1$, resten 0.
$$G = \begin{pmatrix}1&0&0&1&1&1\\0&1&0&1&0&1\\0&0&1&0&1&1\end{pmatrix}$$

## Rask $d_{min}\ge 3$-sjekk for $G = [I_k\mid A]$
- Hver rad i $A$ har minst **to** 1-ere (ellers har $e_i\cdot G$ vekt ≤ 2).
- Alle rader i $A$ er **forskjellige** (ellers har summen av to rader vekt 2).
- … og sjekk summer av 3 rader osv. hvis $k\ge 3$.

## Se også
[[Parity check matrix]] · [[Oppskrift – Kodeord og d_min]] · [[Oppskrift – Konstruere G med dmin 3]]
