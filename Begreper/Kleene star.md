---
aliases: [Kleene-stjerne, stjerne, closure, "r*", Kleene closure, positive closure, "r+", "r?", optional]
tags: [begrep, tema/04]
---
# Kleene star ($r^*$)

> [!abstract] Kort sagt
> $r^*$ = **null eller flere** repetisjoner av $r$. Inkluderer alltid $\varepsilon$.

## Slektninger

| Notasjon | Betyr | Kan skrives som |
|---|---|---|
| $r^*$ | 0 eller flere | – |
| $r^+$ | 1 eller flere | $r r^*$ |
| $r?$ | 0 eller 1 | $r \mid \varepsilon$ |

## Nyttige forenklinger
- $(r^*)^* = r^*$
- $r^* r^* = r^*$
- $(a^* b)^* a^* = (a|b)^*$
- $r^+ \mid \varepsilon = r^*$
- $a^+ b \mid b = a^* b$ (eksamen 2025)

> [!example] $(ab)^*$
> $\{\varepsilon, ab, abab, ababab, \dots\}$ – *ikke* $a^*b^*$!

## Se også
[[Regular expression]] · [[Concatenation]]
