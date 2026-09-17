---
aliases: [symmetrisk, symmetri, symmetry]
tags: [begrep, tema/06]
---
# Symmetric (symmetrisk)

> [!abstract] Kort sagt
> Hvis $a$ er relatert til $b$, er $b$ relatert til $a$: $(a,b)\in R\Rightarrow(b,a)\in R$.

## Slik sjekker du
- **Liste:** for hvert par, finnes det snudde paret?
- **Matrise:** $M_R^T = M_R$ (matrisen er speilsymmetrisk om diagonalen).
- **Motbevis:** ett par $(a,b)\in R$ med $(b,a)\notin R$.

> [!example] Eksempler
> - $=$: ✔
> - «er søsken med»: ✔
> - $\le$: $1\le 2$ men ikke $2\le 1$ ✘
> - $2\mid(a+b)$: $a+b = b+a$ ✔

> [!casio] Casio
> Legg inn $M_R$ som Mat A. Regn `Mat A - Trn Mat A`. Nullmatrise ⟺ symmetrisk.

## Se også
[[Antisymmetric]] (ikke det motsatte!) · [[Transpose]]
