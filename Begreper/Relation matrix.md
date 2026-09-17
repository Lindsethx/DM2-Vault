---
aliases: [relasjonsmatrise, boolsk matrise, adjacency matrix, M_R, identitetsmatrise, identity matrix, matrise]
tags: [begrep, tema/06]
---
# Relation matrix ($M_R$)

> [!abstract] Kort sagt
> For $A = \{a_1, \dots, a_n\}$: en $n\times n$-matrise med $m_{ij} = 1$ hvis $a_i R a_j$, ellers 0. **Rad = fra, kolonne = til.**

> [!example] Øving 6
> $R$ på $\{a,b,c,d,e\}$ = $\{(a,b),(b,c),(c,d),(d,e),(a,a),(b,b),(c,c),(e,c),(d,b),(c,a),(d,d),(e,e)\}$
> $$M_R = \begin{pmatrix}1&1&0&0&0\\0&1&1&0&0\\1&0&1&1&0\\0&1&0&1&1\\0&0&1&0&1\end{pmatrix}$$

## Egenskaper lest fra matrisen

| Egenskap | Matrisekriterium |
|---|---|
| [[Reflexive\|Refleksiv]] | diagonalen er bare 1 ($I \le M_R$) |
| [[Symmetric\|Symmetrisk]] | $M_R^T = M_R$ |
| [[Antisymmetric\|Antisymmetrisk]] | $M_R \land M_R^T \le I$ |
| [[Transitive\|Transitiv]] | $M_R\odot M_R \le M_R$ |

**Identitetsmatrisen** $I_n$ har 1 på diagonalen og 0 ellers. Den er relasjonsmatrisen til $=$, og identitet for matrisemultiplikasjon: $I_n A = A I_n = A$ (fordi $(I A)_{ij} = \sum_k \delta_{ik}a_{kj} = a_{ij}$).

## Boolske funksjoner som matriser (øving 6)
NAND: rader $a\in\{F,T\}$, kolonner $b$: $\begin{pmatrix}1&1\\1&0\end{pmatrix}$. Har NAND en identitet $id$ med $\text{nand}(a,id) = a$? $\text{nand}(F, x) = T$ for alle $x$ → **nei**.

## Se også
[[Boolean matrix product]] · [[Transpose]]
