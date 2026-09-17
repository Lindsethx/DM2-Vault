---
aliases: [Eulers phi, Eulers totientfunksjon, phi, φ(n), totient, Euler phi, eulers phi-funksjon]
tags: [begrep, tema/09]
---
# Euler's totient function $\varphi(n)$

> [!abstract] Kort sagt
> $\varphi(n)$ = antall tall i $\{1,\dots,n\}$ som er [[Coprime|innbyrdes primiske]] med $n$ $= |P_n|$.

## Formler

| Tilfelle | Formel |
|---|---|
| $p$ primtall | $\varphi(p) = p - 1$ |
| primtallspotens | $\varphi(p^k) = p^k - p^{k-1} = p^{k-1}(p-1)$ |
| $\gcd(m,n) = 1$ | $\varphi(mn) = \varphi(m)\varphi(n)$ |
| $p\ne q$ primtall | $\varphi(pq) = (p-1)(q-1)$ |
| generelt | $\varphi(n) = n\prod_{p\mid n}\left(1 - \tfrac1p\right)$ |

> [!example] Øving 10: $\varphi(126)$
> $126 = 2\cdot 3^2\cdot 7$
> $\varphi(126) = 126\cdot\tfrac12\cdot\tfrac23\cdot\tfrac67 = 36$
> eller $\varphi(2)\varphi(9)\varphi(7) = 1\cdot 6\cdot 6 = 36$

> [!example] Eksamen 2024: $\varphi(1024)$
> $1024 = 2^{10}$ → $\varphi = 2^9 = 512$ (alle oddetall under 1024).

> [!casio] Casio-program (valgfritt)
> Lag et PRGM som teller: `?→N:0→C:For 1→K To N:If GCD(K,N)=1:Then C+1→C:IfEnd:Next:C`. Se [[00 Casio-guide#Programmer (valgfritt)|Casio-guide]].

## Se også
[[Oppskrift – Eulers phi]] · [[Euler's theorem]]
