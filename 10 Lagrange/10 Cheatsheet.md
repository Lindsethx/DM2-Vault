---
tags: [cheatsheet, tema/10]
---
# 10 · Cheatsheet – Lagrange

## Lagrange
$H\le G$ endelig ⇒ $|H|$ deler $|G|$ · $|G| = |H|\cdot[G:H]$

## Korollarer
- $|g|$ deler $|G|$
- $g^{|G|} = e$
- $|G|$ primtall ⇒ syklisk, bare trivielle undergrupper
- $H, K\le G$ ⇒ $\operatorname{lcm}(|H|,|K|)$ deler $|G|$
- Omvendt gjelder **ikke** generelt (men gjelder for sykliske)

## Sideklasser
$gH = \{gh : h\in H\}$ · alle har størrelse $|H|$ · like eller disjunkte · partisjon av $G$ · $[G:H]$ = antall

## Typiske svar

| Spørsmål | Svar |
|---|---|
| mulige ordener | divisorer av $\lvert G\rvert$ |
| element av orden $d$? | nei hvis $d\nmid\lvert G\rvert$ |
| $g^2 = e$, $g\ne e$ | $\lvert G\rvert$ partall |
| maks indeks | minste ikke-trivielle $H$ |
| «må $\lvert G\rvert\ge X$?» | moteksempel $\mathbb Z/n$ |

## Fermat-test
$a^{n-1}\not\equiv 1\pmod n$ ⇒ sammensatt · $\equiv 1$ ⇒ ingen konklusjon · Carmichael: 561, 1105, 1729

## Kodeteori
$[(\mathbb Z/2)^n : C] = 2^{n-k}$ · rette alle 1-bits-feil krever $2^{n-k}\ge n+1$
