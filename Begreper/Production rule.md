---
aliases: [regel, regler, produksjonsregel, rules, produksjon]
tags: [begrep, tema/03]
---
# Production rule (regel)

> [!abstract] Kort sagt
> En regel $l \to r$ sier: «du kan erstatte $l$ med $r$». Som par: $(l, r)$.

## Formen avgjør grammatikktypen

| Form på reglene | Type |
|---|---|
| $A \to \varepsilon \mid t \mid tB \mid B$ | 3 – [[Right-regular grammar\|regulær]] |
| $A \to \gamma$ (én ikke-terminal til venstre) | 2 – [[Context-free grammar\|kontekstfri]] |
| $\alpha A \beta \to \alpha\gamma\beta$ | 1 – kontekstsensitiv |
| hva som helst | 0 – ubegrenset |

## Alternativer
`A → x | y` er to regler: $(A, x)$ og $(A, y)$.

## Se også
[[Grammar]] · [[Chomsky hierarchy]]
