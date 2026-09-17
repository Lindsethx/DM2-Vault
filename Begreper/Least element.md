---
aliases: [minste element, minimum, minimalt element, minimal element, least, største element, maksimum]
tags: [begrep, tema/06]
---
# Least element vs minimal element

> [!abstract] Kort sagt
> I en partiell ordning $\preceq$ på $A$:
> - **Minste element** $m$: $m\preceq a$ for **alle** $a$.
> - **Minimalt element** $m$: det finnes **ingen** $a\ne m$ med $a\preceq m$.

## Forskjellen
Et minste element er sammenlignbart med alle og under alle. Et minimalt element har bare ingen under seg – men kan være usammenlignbart med andre.

> [!example] $\{2,3,4,6\}$ med $\mid$
> - Minimale: $2$ og $3$ (ingen i mengden deler dem)
> - Minste: **finnes ikke** ($2\nmid 3$)

## I en total ordning (øving 6)
**Påstand:** hvert minimalt element er et minste element.
**Bevis:** La $m$ være minimalt og $a$ vilkårlig. Totalitet gir $m\preceq a$ eller $a\preceq m$. Hvis $a \preceq m$, sier minimalitet at $a = m$, så $m\preceq a$ (refleksiv). I begge tilfeller $m\preceq a$. ∎

## Se også
[[Well-ordering principle]] · [[Total order]]
