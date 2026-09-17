---
aliases: [primtall, primtallet, prime, primes]
tags: [begrep, tema/02]
---
# Prime number (primtall)

> [!abstract] Kort sagt
> Et heltall $p > 1$ der de eneste positive divisorene er $1$ og $p$. (1 er **ikke** et primtall.)

$2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, \dots$

## Er $n$ et primtall? – √-trikset
Du trenger bare å teste primtall $\le \sqrt{n}$. Går ingen opp, er $n$ et primtall.

> [!example] Er 827 primtall?
> $\sqrt{827} \approx 28{,}8$. Test 2, 3, 5, 7, 11, 13, 17, 19, 23. Ingen går opp → primtall.

## Stor $n$: [[Fermat primality test|Fermat-testen]]
Hvis $a^{n-1} \not\equiv 1 \pmod n$ for en $a$, er $n$ **ikke** primtall.

> [!casio] Casio
> Sjekk om $p \mid n$: `Rmdr` gir 0? Eller bruk TABLE: $Y_1 = $ `MOD(827, X)` for X = 2 … 29 og se etter 0.

## Se også
[[Prime factorization]] · [[Fermat's little theorem]] · [[Euler's totient function]]
