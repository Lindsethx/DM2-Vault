---
aliases: [boolsk matriseprodukt, boolsk produkt, "⊙", Boolean product, matrisemultiplikasjon, matrix multiplication]
tags: [begrep, tema/06]
---
# Boolean matrix product ($\odot$)

> [!abstract] Kort sagt
> Som vanlig matrisemultiplikasjon, men med $\land$ i stedet for $\cdot$ og $\lor$ i stedet for $+$. Resultatet har 1 der det finnes en **vei av lengde 2**.

$$(M\odot N)_{ij} = \bigvee_k (m_{ik}\land n_{kj})$$

## Intuisjon
$(M_R\odot M_R)_{ij} = 1$ ⟺ det finnes $k$ med $i R k$ og $k R j$. Transitivitet krever at hver slik to-stegs-vei også har en direkte pil: $M_R\odot M_R\le M_R$.

> [!example] Eksempel
> $M = \begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$, $M\odot M = \begin{pmatrix}1&1&\mathbf{1}\\0&1&1\\0&0&1\end{pmatrix}$
> Posisjon (1,3) er 1 i produktet, men 0 i $M$ → **ikke transitiv**.

> [!casio] Casio
> Regn vanlig `Mat A × Mat A`. Bytt alle tall $>0$ med 1. Se [[00 Casio-guide#Matriser|Casio-guide]].

## Se også
[[Relation matrix]] · [[Transitive]]
