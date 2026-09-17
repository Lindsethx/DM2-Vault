---
tags: [oppskrift, tema/08]
---
# Oppskrift – Orden og sykliske undergrupper

Se [[Order of an element]] og [[Cyclic group]].

## Finne $|g|$ og $\langle g\rangle$
1. Regn $g, g^2, g^3, \dots$ (additivt: $g, 2g, 3g, \dots$) til du får $e$.
2. Antall steg = $|g|$. Elementene du så = $\langle g\rangle$.
3. Snarveier:
   - $\mathbb{Z}/n$: $|a| = n/\gcd(a,n)$
   - $G\times H$: $|(a,b)| = \operatorname{lcm}(|a|,|b|)$
   - Lagrange: $|g|$ deler $|G|$ – test bare divisorene.

## Finne **alle** sykliske undergrupper
1. Regn $\langle g\rangle$ for hvert element.
2. Stryk duplikater ($\langle g\rangle = \langle g^{-1}\rangle$ osv.).

> [!example] $\mathbb{Z}/3\times\mathbb{Z}/3$ (eksamen 2022)
> $\langle(0,0)\rangle$, $\langle(1,0)\rangle$, $\langle(0,1)\rangle$, $\langle(1,1)\rangle$, $\langle(1,2)\rangle$ – fire av orden 3 + triviell.
> Ikke-sykliske undergrupper: orden må dele 9 → 3 eller 9. Orden 3 er alltid syklisk (primtall), så eneste ikke-sykliske er $G$ selv.

> [!casio] Casio – potenser mod n
> RUN-MAT: skriv `3` EXE. Skriv så `MOD(Ans×3,13)` EXE, EXE, EXE … – hvert trykk gir neste potens. Tell til du ser 1.
