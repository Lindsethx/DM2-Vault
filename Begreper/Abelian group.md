---
aliases: [abelsk gruppe, abelsk, kommutativ gruppe, commutative, kommutativ, abelian]
tags: [begrep, tema/08]
---
# Abelian group (abelsk gruppe)

> [!abstract] Kort sagt
> En gruppe der rekkefølgen ikke betyr noe: $a\cdot b = b\cdot a$ for alle $a,b$.

## Sjekk i Cayley-tabell
Tabellen er **symmetrisk om diagonalen**.

## Eksempler
- Abelsk ✔: $\mathbb{Z}/n$, $P_n$, alle [[Cyclic group|sykliske grupper]], $\mathbb{R}^\times$
- Ikke abelsk ✘: $D_4$ (rotere-så-speile ≠ speile-så-rotere), $S_3$, matriser under multiplikasjon

## Vise at en gruppe *ikke* er abelsk
Finn **ett** par med $ab\ne ba$.

> [!example] $D_4$
> $r$ = rotasjon 90° mot klokka, $s$ = speiling i $y = x$. Følg hjørnet $(1,0)$ (sammensetning $f\cdot g$ = gjør $g$ først):
> - $r\cdot s$: $s$ gir $(0,1)$, så $r$ gir $(-1,0)$
> - $s\cdot r$: $r$ gir $(0,1)$, så $s$ gir $(1,0)$
> Forskjellig → ikke abelsk.

## Se også
[[Group]] · [[Dihedral group]]
