---
aliases: [kongruens, modulo, "≡ (mod n)", "=%n=", mod n, modulær aritmetikk, modular arithmetic, kongruent]
tags: [begrep, tema/06, tema/09]
---
# Congruence modulo $n$

> [!abstract] Kort sagt
> $a\equiv b \pmod n$ ⟺ $n \mid (a-b)$ ⟺ $a$ og $b$ har **samme rest** ved deling på $n$. Kurset skriver det også som $a =_{\%n} b$.

## Regneregler
Hvis $a\equiv a'$ og $b\equiv b'$ (mod $n$):
- $a+b\equiv a'+b'$
- $a\cdot b\equiv a'\cdot b'$
- $a^k\equiv a'^k$

Du kan altså **redusere underveis**.

> [!example] Eksamen 2021: $2257^3 \bmod 5$ (uten kalkulator)
> $2257\equiv 2 \pmod 5$ (siste siffer 7 → rest 2). Så $2257^3\equiv 2^3 = 8\equiv 3$.

## Ekvivalensrelasjon
Refleksiv, symmetrisk, transitiv → deler $\mathbb{Z}$ i $n$ klasser $[0],[1],\dots,[n-1]$. Disse er elementene i [[Integers modulo n|$\mathbb{Z}/n$]].

> [!casio] Casio
> `MOD(2257^3, 5)` eller `MOD_Exp(2257,3,5)`. Se [[00 Casio-guide#Modulær regning|Casio-guide]].

## Se også
[[Division algorithm]] · [[Modular exponentiation]] · [[Integers modulo n]]
