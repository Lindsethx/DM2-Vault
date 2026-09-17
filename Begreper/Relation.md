---
aliases: [relasjon, relasjoner, binær relasjon, binary relation, aRb]
tags: [begrep, tema/06]
---
# Relation (relasjon)

> [!abstract] Kort sagt
> En (binær) relasjon $R$ på $A$ er en **delmengde av $A\times A$** – altså en mengde ordnede par. $aRb$ betyr $(a,b)\in R$.

## Tre måter å se en relasjon på
1. **Mengde av par:** $R = \{(1,1), (1,2), (2,2)\}$
2. **[[Relation matrix|Relasjonsmatrise]]:** 1 på plass $(a,b)$ hvis $aRb$
3. **Graf:** pil fra $a$ til $b$ hvis $aRb$ (løkke for $(a,a)$)
4. **Boolsk funksjon:** $f_R((a,b)) = ((a,b) \in R)$

## De fire egenskapene

| Egenskap | Krav | Graf-bilde |
|---|---|---|
| [[Reflexive]] | $(a,a)\in R$ for alle $a$ | løkke på **alle** noder |
| [[Symmetric]] | $(a,b)\in R\Rightarrow(b,a)\in R$ | alle piler går begge veier |
| [[Antisymmetric]] | $(a,b),(b,a)\in R \Rightarrow a=b$ | ingen dobbeltpiler mellom ulike noder |
| [[Transitive]] | $(a,b),(b,c)\in R\Rightarrow(a,c)\in R$ | hver «omvei» har en snarvei |

## Kombinasjoner
- [[Equivalence relation|Ekvivalensrelasjon]]: refleksiv + symmetrisk + transitiv
- [[Partial order|Partiell ordning]]: refleksiv + antisymmetrisk + transitiv
- [[Total order|Total ordning]]: partiell + alle par sammenlignbare

## Se også
[[Oppskrift – Relasjonsegenskaper]] · [[06 Relasjoner]]
