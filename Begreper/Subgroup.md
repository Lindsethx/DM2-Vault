---
aliases: [undergruppe, undergrupper, subgroups, H ⊂ G, trivial subgroup, triviell undergruppe, proper subgroup, ekte undergruppe]
tags: [begrep, tema/08]
---
# Subgroup (undergruppe)

> [!abstract] Kort sagt
> $H\subseteq G$ er en undergruppe hvis $H$ selv er en gruppe med **samme** operasjon.

## Test (endelig $H$)
1. $H$ er ikke tom (inneholder $e$).
2. Lukket: $a,b\in H\Rightarrow ab\in H$.
3. Lukket under inverser: $a\in H \Rightarrow a^{-1}\in H$.

(For endelige mengder følger 3 fra 2.)

## Triviell og ekte
- **Trivielle** undergrupper: $\{e\}$ og $G$.
- **Ekte** (proper): $H\ne G$.

> [!example] $\mathbb{Z}/6$
> - $\{0, 3\}$: $3+3 = 0$ ✔ undergruppe
> - $\{0, 2, 4\}$ ✔
> - $\{0, 1\}$: $1+1 = 2\notin$ ✘

> [!example] $D_4$
> Rotasjonene $\{id, r, r^2, r^3\}$ er en abelsk ekte undergruppe av orden 4.

> [!tip] Minste undergruppe som inneholder $g$
> Det er $\langle g\rangle$ – bare gå gjennom $g, g^2, g^3, \dots$

## Se også
[[Lagrange's theorem]] · [[Cyclic group]] · [[Coset]]
