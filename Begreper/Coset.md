---
aliases: [sideklasse, venstre sideklasse, left coset, gH, a+H, cosets]
tags: [begrep, tema/10, tema/12]
---
# Coset (sideklasse)

> [!abstract] Kort sagt
> For en undergruppe $H\subseteq G$ og $g\in G$: $gH = \{g\cdot h : h\in H\}$. Additivt: $g + H$.

## Egenskaper
- Alle sideklasser har **samme størrelse** $|H|$.
- To sideklasser er enten **like** eller **disjunkte**.
- De danner en [[Partition|partisjon]] av $G$.
- $gH = H \iff g\in H$.

Derfor: antall sideklasser $= |G|/|H|$ – dette er [[Lagrange's theorem|Lagrange]].

> [!example] $H = \{0, 3\}$ i $\mathbb{Z}/6$
> $0 + H = \{0,3\}$, $1 + H = \{1, 4\}$, $2 + H = \{2, 5\}$. Tre sideklasser, hver av størrelse 2.

## I kodeteori
Mottatt streng $r$ ligger i sideklassen $r + C$ (der $C$ = kodeordene). Alle i samme sideklasse har samme [[Syndrome|syndrom]]. Se [[Coset leader decoding]].

## Se også
[[Lagrange's theorem]] · [[Equivalence class]] · [[Index of a subgroup]]
