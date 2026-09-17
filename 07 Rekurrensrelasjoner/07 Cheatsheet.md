---
tags: [cheatsheet, tema/07]
---
# 7 · Cheatsheet – Rekurrensrelasjoner

## Homogen, orden 2: $a_n + Ba_{n-1} + Ca_{n-2} = 0$
Karakteristisk: $r^2 + Br + C = 0$, $r = \dfrac{-B\pm\sqrt{B^2 - 4C}}{2}$

| Diskriminant | Røtter | $a_n$ |
|---|---|---|
| $> 0$ | $r_1\ne r_2$ | $c_1r_1^n + c_2r_2^n$ |
| $= 0$ | $r$ | $(c_1 + c_2 n)r^n$ |
| $< 0$ | $ke^{\pm i\theta}$ | $k^n(c_1\cos n\theta + c_2\sin n\theta)$ |

## Polarform
$k = \sqrt{x^2+y^2}$, $\theta$ = vinkel (**sjekk kvadrant**)
$\pm i\to\pi/2$ · $1\pm i\to\pi/4$ · $-1\pm i\to 3\pi/4$ · $\tfrac{\sqrt3}2\pm\tfrac12 i\to\pi/6$ · $\tfrac12\pm\tfrac{\sqrt3}2i\to\pi/3$

## Startverdier
$n = 0$ og $n = 1$ inn i generell løsning → 2 ligninger → $c_1, c_2$

## Baklengs
$c_n = Ar_1^n + Br_2^n$ ⇒ $c_n - (r_1 + r_2)c_{n-1} + r_1r_2\,c_{n-2} = 0$

## Ikke-homogen: $\dots = q(n)$
$a_n = a_n^{(h)} + a_n^{(p)}$ · gjett: konstant → $D$ · lineær → $Dn + E$ · $s^n$ → $Ds^n$ (gang med $n$ ved kollisjon)

## Første orden
$a_n = Ba_{n-1} + f(n)$ ⇒ $a_n = B^na_0 + \sum_{i=0}^{n-1}B^if(n-i)$

## Periode
$k = 1$, $\theta = 2\pi\cdot\frac pq$ (forkortet) ⇒ periode $q$. F.eks. $\theta = \pi/6$ → 12.

## Casio
EQUA → POLY (røtter, sett `r∠θ` for polar) · EQUA → SIML (konstanter) · RECUR (tabell) · TABLE (sjekk formel)
