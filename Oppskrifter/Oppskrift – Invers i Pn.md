---
tags: [oppskrift, tema/09]
---
# Oppskrift – Finn inversen til $a$ i $P_n$

Se [[Modular inverse]].

## Steg
1. **Er $a\in P_n$?** Sjekk $\gcd(a,n) = 1$. Nei → ingen invers.
2. **Små $n$:** prøv $a\cdot 1, a\cdot 2, \dots$ mod $n$ til du får 1. Eller bruk triks: $n - 1\equiv -1$ er sin egen invers.
3. **Store $n$:** [[Extended Euclidean algorithm|utvidet Euklid]] på $(a, n)$ → $xa + yn = 1$ → $a^{-1} = x\bmod n$ (legg til $n$ hvis $x < 0$).
4. **Sjekk:** $a\cdot x\bmod n = 1$.

> [!example] $28^{-1}$ i $P_{211}$ (eksamen 2021)
> | x | y | rest |
> |---|---|---|
> | 1 | 0 | 28 |
> | 0 | 1 | 211 |
> | −7 | 1 | 15 |
> | 8 | −1 | 13 |
> | −15 | 2 | 2 |
> | 98 | −13 | 1 |
>
> $98\cdot 28 - 13\cdot 211 = 2744 - 2743 = 1$ → $28^{-1} = 98$.

> [!casio] Casio
> - Sjekk: `MOD(28×98,211)` → 1
> - Snarvei hvis $n$ er primtall: `MOD_Exp(28,211-2,211)` → 98
> - Ellers: `MOD_Exp(a, φ(n)-1, n)`
