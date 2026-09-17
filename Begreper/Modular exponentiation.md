---
aliases: [modulær potens, modpotens, rask potensering, MOD_Exp, square and multiply, gjentatt kvadrering]
tags: [begrep, tema/09]
---
# Modular exponentiation ($a^k\bmod n$)

> [!abstract] Kort sagt
> Regn store potenser mod $n$ uten å regne ut hele tallet – reduser underveis.

## Tre triks for hånd
1. **Reduser basen:** $2257^3\equiv 2^3\pmod 5$.
2. **Reduser eksponenten** ([[Euler's theorem|Euler]]): $a^k\equiv a^{k\bmod\varphi(n)}$ hvis $\gcd(a,n)=1$.
3. **Gjentatt kvadrering:** $a^{13} = a^8\cdot a^4\cdot a$; regn $a^2, a^4, a^8$ mod $n$.

> [!example] $3^{13}\bmod 7$
> $3^2 = 9\equiv 2$, $3^4\equiv 4$, $3^8\equiv 16\equiv 2$.
> $3^{13} = 3^8\cdot3^4\cdot3\equiv 2\cdot4\cdot3 = 24\equiv 3$.

> [!casio] Casio
> `MOD_Exp(3,13,7)` → 3. (OPTN → NUM. Finnes den ikke på din OS-versjon: `MOD(3^13,7)` fungerer så lenge tallet ikke blir for stort for 15 siffer.)

## Se også
[[Congruence modulo n]] · [[Fermat primality test]]
