---
aliases: [Eulers teorem, Euler theorem, Euler-Fermat]
tags: [begrep, tema/09]
---
# Euler's theorem (Eulers teorem)

> [!abstract] Kort sagt
> $$\gcd(a,n) = 1 \;\Rightarrow\; a^{\varphi(n)}\equiv 1\pmod n$$

## Hvorfor? (Lagrange!)
$a\in P_n$, og $|P_n| = \varphi(n)$. [[Lagrange's theorem|Lagrange]] ⇒ ordenen til $a$ deler $\varphi(n)$ ⇒ $a^{\varphi(n)} = e = 1$.

## Bruk: reduser store eksponenter
$a^k\equiv a^{k \bmod \varphi(n)}\pmod n$

> [!example] $3^{100}\bmod 7$
> $\varphi(7) = 6$, $100 = 16\cdot 6 + 4$ → $3^{100}\equiv 3^4 = 81\equiv 4$.

> [!casio] Casio
> `MOD_Exp(3,100,7)` → 4.

## Spesialtilfelle
$n = p$ primtall → [[Fermat's little theorem]].

## Se også
[[Euler's totient function]] · [[RSA]]
