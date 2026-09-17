---
aliases: [gcd, største felles divisor, sfd, greatest common divisor, gcd(a,b)]
tags: [begrep, tema/02]
---
# GCD – største felles divisor

> [!abstract] Kort sagt
> $\gcd(a,b)$ er det **største** heltallet som deler både $a$ og $b$.

## Tre måter
1. **Primfaktorisering:** felles primtall, **laveste** potens.
2. **[[Euclidean algorithm|Euklids algoritme]]:** $\gcd(a,b) = \gcd(b, a \bmod b)$, $\gcd(a,0) = a$. Raskest for store tall.
3. **Kalkulator:** `GCD(a,b)`.

> [!example] $\gcd(504, 864)$
> $504 = 2^3\cdot 3^2 \cdot 7$, $864 = 2^5 \cdot 3^3$ → $\gcd = 2^3 \cdot 3^2 = 72$

## Viktige fakta
- $\gcd(a,b) = 1$: $a$ og $b$ er [[Coprime|innbyrdes primiske]].
- [[Bézout's identity|Bézout]]: $\gcd(a,b) = ax + by$ for noen heltall $x, y$.
- $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = a \cdot b$.

> [!casio] Casio
> RUN-MAT → OPTN → NUM → `GCD(468,663)` → 39. Se [[00 Casio-guide#GCD, LCM og rest|Casio-guide]].

## Se også
[[LCM]] · [[Extended Euclidean algorithm]] · [[Oppskrift – GCD, LCM og Bézout]]
