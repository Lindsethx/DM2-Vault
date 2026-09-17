---
aliases: [Fermat-test, primtallstest, Carmichael-tall, Carmichael number, pseudoprimtall, pseudoprime]
tags: [begrep, tema/10]
---
# Fermat primality test

> [!abstract] Kort sagt
> Velg $a$ med $1 < a < n$. Hvis $a^{n-1}\not\equiv 1\pmod n$, er $n$ **garantert ikke primtall**. Hvis $\equiv 1$: *ingen konklusjon*.

## Øving 10: vis at 527 og 1105 ikke er primtall
- $527$: $2^{526}\bmod 527 = 64 \ne 1$ → ikke primtall. ($527 = 17\cdot 31$)
- $1105$: $2^{1104}\equiv 1$ – hjelper ikke! Prøv en $a$ som deler en faktor, f.eks. $a = 5$: $5^{1104}\bmod 1105 = 885\ne 1$ → ikke primtall.

> [!info] Carmichael-tall
> $1105 = 5\cdot 13\cdot 17$ er et **Carmichael-tall**: $a^{1104}\equiv 1$ for *alle* $a$ med $\gcd(a,1105) = 1$. Fermat-testen lures av alle slike baser. Bare baser som deler en faktor avslører det – og da har du jo i praksis funnet en faktor.

> [!casio] Casio
> `MOD_Exp(2,526,527)` → 64. `MOD_Exp(5,1104,1105)` → 885.
> Uten MOD_Exp: gjentatt kvadrering med `MOD(Ans^2, 527)`.

## Se også
[[Fermat's little theorem]] · [[Oppskrift – Fermat-test og modpotens]]
