---
aliases: [transponert, transponering, transponert matrise, "A^T", Trn]
tags: [begrep, tema/06]
---
# Transpose ($A^T$)

> [!abstract] Kort sagt
> Speil matrisen om diagonalen: rad $i$ blir kolonne $i$. $(A^T)_{ij} = a_{ji}$.

- For en relasjonsmatrise: $M_R^T$ er matrisen til den **omvendte** relasjonen $R^{-1}$.
- $(A^T)^T = A$
- $(AB)^T = B^T A^T$

## «Transpose» som relasjon (øving 6)
$A\ R\ B \iff B = A^T$ på matriser:

| Egenskap | Svar | Hvorfor |
|---|---|---|
| Refleksiv | ✘ | $A = A^T$ bare for symmetriske matriser |
| Symmetrisk | ✔ | $B = A^T \Rightarrow A = B^T$ |
| Antisymmetrisk | ✘ | $A$ ikke-symmetrisk: $A R A^T$ og $A^T R A$, men $A\ne A^T$ |
| Transitiv | ✘ | $A R A^T R A$, men $A R A$ krever $A = A^T$ |

> [!casio] Casio
> OPTN → MAT → `Trn`. F.eks. `Trn Mat A`.

## Se også
[[Relation matrix]] · [[Symmetric]]
