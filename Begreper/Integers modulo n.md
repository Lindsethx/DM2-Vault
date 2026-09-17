---
aliases: [Z/n, "ℤ/n", heltall modulo n, restklassegruppe, Z_n, additiv gruppe mod n]
tags: [begrep, tema/08]
---
# Integers modulo $n$ ($\mathbb{Z}/n$, $+$)

> [!abstract] Kort sagt
> $\{0, 1, \dots, n-1\}$ med addisjon **mod $n$**. En syklisk gruppe av orden $n$.

- Nøytralt element: $0$
- Invers: $-a = n - a$
- Generator: $1$ (og alle $k$ med $\gcd(k,n) = 1$)
- Orden av $a$: $n/\gcd(a,n)$
- Undergrupper: nøyaktig én for hver divisor $d$ av $n$: $\langle n/d\rangle$

> [!example] $\mathbb{Z}/4$
> | + | 0 | 1 | 2 | 3 |
> |---|---|---|---|---|
> | 0 | 0 | 1 | 2 | 3 |
> | 1 | 1 | 2 | 3 | 0 |
> | 2 | 2 | 3 | 0 | 1 |
> | 3 | 3 | 0 | 1 | 2 |
>
> Ordener: $|0|=1$, $|1|=4$, $|2|=2$, $|3|=4$.

> [!example] Moteksempel fra eksamen 2025
> $G = \mathbb{Z}/8$ har undergrupper $H = \{0,4\}$ (orden 2) og $K = \{0,2,4,6\}$ (orden 4). Viser at $|G|$ ikke *må* være $\ge 16$.

## Se også
[[Multiplicative group Pn]] · [[Direct product]] · [[Congruence modulo n]]
