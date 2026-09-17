---
aliases: [delmengde, "⊆", undermengde]
tags: [begrep, tema/01]
---
# Subset ($\subseteq$)

> [!abstract] Kort sagt
> $A \subseteq S$ betyr: **hvert element i $A$ er også et element i $S$**. $A$ må selv være en mengde.

## Definisjon
$$A \subseteq S \iff \forall x\,(x \in A \Rightarrow x \in S)$$

## Slik sjekker du
1. Er $A$ skrevet som en mengde (med krøllparenteser)? Hvis ikke → usant. Et bart tall er aldri en delmengde.
2. Ta hvert element *inni* $A$ og sjekk om det er et [[Element of|element]] i $S$.

> [!example] Eksempel
> $S = \{8, \{3\}, \{\{8\}\}\}$
> - $\{8\} \subseteq S$? Elementet inni er $8$, og $8 \in S$ ✔
> - $\{3\} \subseteq S$? Elementet inni er $3$, men $3 \notin S$ ✘
> - $\{\{3\}\} \subseteq S$? Elementet inni er $\{3\}$, og $\{3\} \in S$ ✔

## Nyttige fakta
- $\emptyset \subseteq S$ for **alle** $S$ (det finnes ingen elementer som kan feile).
- $S \subseteq S$ alltid.
- Hvis $S$ har $n$ elementer, har $S$ nøyaktig $2^n$ delmengder. Se [[Power set]].

## Se også
[[Proper subset]] · [[Element of]] · [[Oppskrift – Element eller delmengde]]
