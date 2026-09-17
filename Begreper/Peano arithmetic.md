---
aliases: [Peano-aritmetikk, Peano addisjon, Peano multiplikasjon, definisjon av addisjon, definition of addition, "+.1", "+.2", "·.1", "·.2"]
tags: [begrep, tema/01]
---
# Peano arithmetic (addisjon, multiplikasjon, potens)

> [!abstract] Kort sagt
> Regning definert **rekursivt** på det *venstre* argumentet, med [[Successor function|$s$]].

## Definisjonene

| Navn | Regel |
|---|---|
| +.1 | $0 + a = a$ |
| +.2 | $s(x) + a = s(x + a)$ |
| ·.1 | $0 \cdot a = 0$ |
| ·.2 | $s(x)\cdot a = (x\cdot a) + a$ |
| ^.1 | $a^0 = s(0)$ |
| ^.2 | $a^{s(x)} = a^x \cdot a$ |

## Intuisjon for +.2
«(x+1) + a = (x + a) + 1». Du flytter én $s$ utenfor og krymper venstre argument. Gjenta til venstre side er 0, bruk da +.1.

> [!example] Regn ut $2 + 1$
> $$\begin{aligned}2 + 1 &= s(1) + 1 && n.2\\ &= s(1 + 1) && +.2\\ &= s(s(0) + 1) && n.1\\ &= s(s(0+1)) && +.2\\ &= s(s(1)) && +.1\\ &= 3\end{aligned}$$

> [!warning] Viktig
> Reglene virker på **venstre** argument. $a + 0 = a$ og $n \cdot 0 = 0$ er *ikke* definisjoner – de må bevises med [[Mathematical induction|induksjon]] (eksamen 2023 oppg. 2).

## Se også
[[Peano axioms]] · [[Oppskrift – Peano-bevis]] · [[Recursive definition]]
