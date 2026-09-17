---
aliases: [karakteristisk ligning, karakteristisk polynom, characteristic polynomial, karakteristiske røtter]
tags: [begrep, tema/07]
---
# Characteristic equation (karakteristisk ligning)

> [!abstract] Kort sagt
> For $a_n + B a_{n-1} + C a_{n-2} = 0$: bytt $a_{n-k}$ med $r^{2-k}$ → $r^2 + Br + C = 0$.

| Rekurrens | Karakteristisk ligning |
|---|---|
| $a_n - 5a_{n-1} + 6a_{n-2} = 0$ | $r^2 - 5r + 6 = 0$ |
| $a_n - 4a_{n-1} + 4a_{n-2} = 0$ | $r^2 - 4r + 4 = 0$ |
| $a_{n+2} - \sqrt3\, a_{n+1} + a_n = 0$ | $r^2 - \sqrt3\, r + 1 = 0$ |
| $a_n + 2a_{n-1} + 2a_{n-2} = 0$ | $r^2 + 2r + 2 = 0$ |

## Baklengs: fra løsning til rekurrens (eksamen 2025)
Har du $c_n = r_1^n + r_2^n$, er $r_1, r_2$ røttene i
$$(x - r_1)(x - r_2) = x^2 - (r_1 + r_2)x + r_1 r_2 = 0$$
så rekurrensen er $c_n - (r_1+r_2)c_{n-1} + r_1r_2\,c_{n-2} = 0$.

> [!example] $c_n = (3+\sqrt{13})^n + (3-\sqrt{13})^n$
> $r_1 + r_2 = 6$, $r_1 r_2 = 9 - 13 = -4$ → $c_n - 6c_{n-1} - 4c_{n-2} = 0$

> [!casio] Casio
> EQUA → POLY → 2 → skriv $a, b, c$ → SOLV. Sett Complex Mode til `a+bi` eller `r∠θ` for komplekse røtter.

## Se også
[[Linear homogeneous recurrence]] · [[Oppskrift – Finn rekurrens fra løsning]]
