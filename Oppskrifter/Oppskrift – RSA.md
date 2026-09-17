---
tags: [oppskrift, tema/09]
---
# Oppskrift – RSA for hånd

Se [[RSA]].

## Steg
1. $n = pq$, $m = (p-1)(q-1)$.
2. Velg $x$ med $\gcd(x,m) = 1$ (sjekk med Euklid).
3. $y = x^{-1}\bmod m$ ([[Oppskrift – Invers i Pn]]).
4. Krypter $c = M^x\bmod n$, dekrypter $M = c^y\bmod n$.
5. Sjekk at dekryptering gir originalen.

> [!example] $p = 5$, $q = 11$, $x = 3$
> $n = 55$, $m = 40$. $\gcd(3,40) = 1$ ✔.
> $3y\equiv 1\pmod{40}$: $3\cdot 27 = 81 = 2\cdot40 + 1$ → $y = 27$.
> $M = 2$: $c = 2^3 = 8$. $8^{27}\bmod 55 = 2$ ✔

> [!casio] Casio
> `MOD_Exp(8,27,55)` → 2. `GCD(3,40)` → 1.
