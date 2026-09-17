---
tags: [cheatsheet, tema/09]
---
# 9 · Cheatsheet – $P_n$ og modulær aritmetikk

## $P_n$
$P_n = \{1\le k< n : \gcd(k,n) = 1\}$ med $\cdot\bmod n$ · $|P_n| = \varphi(n)$ · abelsk

## $\varphi(n)$

| | |
|---|---|
| $p$ | $p - 1$ |
| $p^k$ | $p^{k-1}(p-1)$ |
| $pq$ | $(p-1)(q-1)$ |
| $\gcd(m,n)=1$ | $\varphi(m)\varphi(n)$ |
| generelt | $n\prod_{p\mid n}(1 - 1/p)$ |

## Invers
$a^{-1}$ finnes ⟺ $\gcd(a,n) = 1$ · utvidet Euklid: $ax + ny = 1$ ⇒ $a^{-1} = x\bmod n$ · $(n-1)^{-1} = n - 1$

## Teoremer
- **Euler:** $\gcd(a,n) = 1\Rightarrow a^{\varphi(n)}\equiv 1$
- **Fermat:** $p$ primtall, $p\nmid a\Rightarrow a^{p-1}\equiv1$
- Reduser eksponent: $a^k\equiv a^{k\bmod\varphi(n)}$
- Invers via Euler: $a^{-1}\equiv a^{\varphi(n)-1}$

## Regning mod $n$
Reduser underveis: $(a\cdot b)\bmod n = ((a\bmod n)(b\bmod n))\bmod n$ · Kvadrer gjentatt for store potenser

## RSA
$n = pq$ · $m = (p-1)(q-1)$ · $\gcd(x,m) = 1$ · $xy\equiv1\pmod m$ · $c = M^x\bmod n$ · $M = c^y\bmod n$

## Casio
`GCD(a,n)` · `MOD(a,n)` · `MOD_Exp(a,k,n)` (OPTN → NUM)
