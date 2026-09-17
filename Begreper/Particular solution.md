---
aliases: [partikulær løsning, spesiell løsning, particular solution, special solution]
tags: [begrep, tema/07]
---
# Particular solution (partikulær løsning)

> [!abstract] Kort sagt
> **Én** konkret løsning av en [[Non-homogeneous recurrence|ikke-homogen]] rekurrens – uten frie konstanter.

> [!warning] Ordbruk
> Løsningsforslagene bruker også «particular/special solution» om løsningen *etter* at startverdiene er satt inn. Les konteksten.

## Gjett form etter høyresiden $q(n)$

| $q(n)$ | Prøv $a_n^{(p)} =$ |
|---|---|
| konstant $c$ | $D$ |
| lineær $an + b$ | $Dn + E$ |
| $c\cdot s^n$ | $D\, s^n$ |

Kolliderer gjetningen med en homogen løsning (f.eks. $s$ er en rot), gang med $n$.

> [!example] $a_n - 5a_{n-1} + 6a_{n-2} = 4$
> Prøv $a_n = D$: $D - 5D + 6D = 2D = 4 \Rightarrow D = 2$.

## Se også
[[Non-homogeneous recurrence]]
