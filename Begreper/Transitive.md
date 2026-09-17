---
aliases: [transitiv, transitivitet, transitivity]
tags: [begrep, tema/06]
---
# Transitive (transitiv)

> [!abstract] Kort sagt
> Hvis $a$ er relatert til $b$ og $b$ til $c$, er $a$ relatert til $c$.
> $$(a,b)\in R\land(b,c)\in R\Rightarrow(a,c)\in R$$

## Slik sjekker du (endelig liste)
For **hvert** par $(a,b)$: se på alle par som **starter** med $b$, $(b,c)$. Finnes $(a,c)$? Én som mangler → ikke transitiv.

- **Matrise:** $M_R \odot M_R \le M_R$ ([[Boolean matrix product|boolsk produkt]]).

> [!example] Øving 6
> $R$ inneholder $(a,b)$ og $(b,c)$, men ikke $(a,c)$ → **ikke transitiv**.

> [!example] Bevis for uendelig mengde (eksamen 2025)
> $aRb \iff 2\mid(a+b)$. Anta $a+b = 2n$ og $b+c = 2m$. Legg sammen: $a + 2b + c = 2n+2m$, så $a+c = 2(n+m-b)$ ✔

> [!casio] Casio
> Mat A = $M_R$. Regn `Mat A × Mat A`. Alle posisjoner med tall $>0$ må ha 1 i Mat A. Se [[00 Casio-guide#Matriser|Casio-guide]].

## Se også
[[Relation]] · [[Boolean matrix product]]
