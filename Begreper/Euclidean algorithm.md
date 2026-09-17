---
aliases: [Euklids algoritme, euklidsk algoritme, Euclid]
tags: [begrep, tema/02]
---
# Euclidean algorithm (Euklids algoritme)

> [!abstract] Kort sagt
> $\gcd(a, b) = \gcd(b,\ a \bmod b)$. Gjenta til resten er 0. **Siste ikke-null rest** er gcd.

## Hvorfor virker det?
Alt som deler $a$ og $b$ deler også $a - qb = r$. Så felles divisorer bevares, men tallene krymper.

> [!example] $\gcd(99, 44)$
> $$\begin{aligned}99 &= 2 \cdot 44 + 11\\ 44 &= 4\cdot 11 + 0\end{aligned}$$
> Siste ikke-null rest: $\gcd = 11$. Da er $\operatorname{lcm} = 99\cdot 44/11 = 396$.

> [!example] $\gcd(663, 468)$
> $$\begin{aligned}663 &= 1\cdot 468 + 195\\ 468 &= 2\cdot 195 + 78\\ 195 &= 2\cdot 78 + 39\\ 78 &= 2\cdot 39 + 0\end{aligned}$$
> $\gcd = 39$

> [!casio] Casio
> Hvert steg: `663 Rmdr 468` → 195, `468 Rmdr 195` → 78, … Eller bare `GCD(663,468)` for å sjekke svaret.

## Se også
[[Extended Euclidean algorithm]] · [[GCD]]
