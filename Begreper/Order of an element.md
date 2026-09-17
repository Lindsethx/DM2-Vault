---
aliases: [orden av element, elementorden, "|g|", order of element, ord(g)]
tags: [begrep, tema/08]
---
# Order of an element ($|g|$)

> [!abstract] Kort sagt
> Minste $n > 0$ med $g^n = e$. (Additiv notasjon: minste $n$ med $n\cdot g = 0$.)

## Fakta
- $|g| = |\langle g\rangle|$ – orden til elementet = størrelsen på den [[Cyclic group|sykliske undergruppa]] det genererer.
- $|g|$ **deler** $|G|$ ([[Lagrange's theorem|Lagrange]]).
- $|e| = 1$, og $e$ er det eneste med orden 1.
- I $\mathbb{Z}/n$: $|a| = n/\gcd(a,n)$.
- I $G\times H$: $|(a,b)| = \operatorname{lcm}(|a|, |b|)$.

> [!example] Eksempler
> - $\mathbb{Z}/6$: $|4| = 6/\gcd(4,6) = 3$ → $4, 2, 0$ ✔
> - $P_{13}$: $3^1=3,\ 3^2 = 9,\ 3^3 = 27\equiv 1$ → $|3| = 3$
> - $\mathbb{Z}/3\times\mathbb{Z}/6\times\mathbb{Z}/10$: $|(2,2,2)| = \operatorname{lcm}(3, 3, 5) = 15$

> [!casio] Casio
> Multiplikativ: TABLE med `MOD_Exp(3,X,13)` for X = 1…12, finn første 1. Eller RUN-MAT: `3` EXE, så `MOD(Ans×3,13)` EXE EXE EXE … og tell.

## Se også
[[Cyclic group]] · [[Oppskrift – Orden og sykliske undergrupper]]
