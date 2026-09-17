---
aliases: [partiell ordning, delvis ordning, partial ordering, poset, partielt ordnet mengde]
tags: [begrep, tema/06]
---
# Partial order (partiell ordning)

> [!abstract] Kort sagt
> En relasjon som er [[Reflexive|refleksiv]], [[Antisymmetric|antisymmetrisk]] og [[Transitive|transitiv]]. Den ordner elementer, men ikke nødvendigvis *alle* par.

## Eksempler fra forelesning

| Partiell ordning ✔ | Ikke partiell ordning ✘ |
|---|---|
| $\le$, $\ge$ | $<$, $>$ (ikke refleksive) |
| $\subseteq$, $\supseteq$ | $\subset$ (ikke refleksiv) |
| $=$ | $\ne$ |
| $a \mid b$ på $\mathbb{N}$ | $A\times A$ (ikke antisymmetrisk) |
| [[Lexicographic order\|leksikografisk]] | $=_{\%n}$ (ikke antisymmetrisk) |

> [!example] Par-ordning (eksamen 2021)
> $(a,b)\le_2(c,d) \iff a\le c\land b\le d$. Hver egenskap arves komponentvis fra $\le$.
> Men den er **ikke total**: $(1,2)$ og $(2,1)$ kan ikke sammenlignes.

## Se også
[[Total order]] · [[Least element]]
