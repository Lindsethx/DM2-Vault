---
tags: [oppskrift, tema/09]
---
# Oppskrift – Regn ut $\varphi(n)$

Se [[Euler's totient function]].

## Steg
1. Primtallsfaktoriser: $n = p_1^{e_1}\cdots p_k^{e_k}$.
2. $\varphi(n) = \prod p_i^{e_i - 1}(p_i - 1)$.
3. Alternativt: $\varphi(n) = n\prod(1 - 1/p_i)$.

| $n$ | Faktorisering | $\varphi(n)$ |
|---|---|---|
| 13 | 13 | 12 |
| 36 | $2^2\cdot 3^2$ | $2\cdot1\cdot3\cdot2 = 12$ |
| 55 | $5\cdot 11$ | $4\cdot 10 = 40$ |
| 126 | $2\cdot3^2\cdot7$ | $1\cdot 6\cdot 6 = 36$ |
| 1024 | $2^{10}$ | $2^9 = 512$ |

## «Tell elementene» (eksamen 2024a)
List $1..n$ og stryk de som har felles faktor med $n$. $P_8$: stryk partall → $\{1,3,5,7\}$ → $\varphi(8) = 4$.
