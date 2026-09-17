---
aliases: [konkatenering, sammensetting, rs, sammenkjeding]
tags: [begrep, tema/04]
---
# Concatenation (konkatenering)

> [!abstract] Kort sagt
> $rs$: en streng fra $r$ **etterfulgt av** en streng fra $s$.

$$L(rs) = \{xy : x \in L(r),\ y\in L(s)\}$$

- $\varepsilon r = r\varepsilon = r$
- $\emptyset r = \emptyset$
- Ikke kommutativ: $ab \neq ba$

> [!example] Eksempel
> $L(a|b) = \{a,b\}$, $L(c|d) = \{c,d\}$ → $L((a|b)(c|d)) = \{ac, ad, bc, bd\}$

## Se også
[[Regular expression]] · [[Kleene star]]
