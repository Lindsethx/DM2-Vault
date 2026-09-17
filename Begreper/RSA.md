---
aliases: [RSA-kryptering, RSA encryption, offentlig nøkkel, public key]
tags: [begrep, tema/09]
---
# RSA

> [!abstract] Kort sagt
> Offentlig-nøkkel-kryptering basert på at det er lett å gange primtall, men vanskelig å faktorisere.

## Oppsett
1. Velg primtall $p, q$. $n = pq$.
2. $m = \varphi(n) = (p-1)(q-1)$.
3. Offentlig eksponent $x$ med $\gcd(x, m) = 1$.
4. Privat eksponent $y$ med $xy\equiv 1\pmod m$ ([[Extended Euclidean algorithm|utvidet Euklid]]).
5. Offentlig nøkkel $(n,x)$, privat $(n,y)$.

## Bruk
- Krypter: $c = M^x\bmod n$
- Dekrypter: $M = c^y\bmod n$

## Hvorfor virker det?
$c^y = M^{xy} = M^{1 + km} = M\cdot(M^{\varphi(n)})^k\equiv M$ ([[Euler's theorem|Euler]], når $\gcd(M,n) = 1$ – som nesten alltid er tilfelle, se [[Multiplicative group Pn]]).

> [!example] Lite eksempel
> $p = 5$, $q = 11$, $n = 55$, $m = 40$. $x = 3$. $3y\equiv 1\pmod{40}$ → $y = 27$.
> Krypter $M = 2$: $2^3 = 8$. Dekrypter: $8^{27}\bmod 55 = 2$ ✔

> [!casio] Casio
> `MOD_Exp(8,27,55)` → 2.

## Se også
[[Oppskrift – RSA]] · [[Modular inverse]]
