---
tags: [oppskrift, tema/09, tema/10]
---
# Oppskrift – Fermat-test og store potenser mod $n$

Se [[Fermat primality test]] og [[Modular exponentiation]].

## A. Bevis at $n$ ikke er primtall
1. Velg $a$ (start med 2).
2. Regn $a^{n-1}\bmod n$.
3. $\ne 1$ → «Ved Fermats lille teorem er $n$ ikke primtall.»
4. $= 1$ → prøv ny $a$. Blir det 1 for mange $a$ (Carmichael-tall): velg $a$ med $\gcd(a,n) > 1$.

## B. Regn $a^k\bmod n$ for hånd
1. Reduser $a$ mod $n$.
2. Er $\gcd(a,n) = 1$: reduser $k$ mod $\varphi(n)$.
3. Skriv $k$ binært, kvadrer gjentatte ganger, gang sammen de du trenger.

> [!example] Uten kalkulator: $2257^3\bmod 5$
> $2257\equiv 2$ → $2^3 = 8\equiv 3$.

> [!casio] Casio
> `MOD_Exp(2,526,527)` → 64 ≠ 1 → 527 ikke primtall.
> Uten MOD_Exp: $526 = 512 + 8 + 4 + 2$. Regn `2` → `MOD(Ans²,527)` gjentatte ganger for $2^2, 2^4, 2^8, \dots, 2^{512}$, noter de du trenger, og gang sammen mod 527.

## C. Tolk resultatet riktig

| Resultat | Konklusjon |
|---|---|
| $a^{n-1}\not\equiv 1$ | $n$ er **sammensatt** |
| $a^{n-1}\equiv 1$ | **ingen konklusjon** |
