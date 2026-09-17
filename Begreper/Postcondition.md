---
aliases: [etterkrav, postbetingelse, post, postcondition, ensures]
tags: [begrep, tema/05]
---
# Postcondition (etterkrav)

> [!abstract] Kort sagt
> Det som skal være sant **etter** at koden er kjørt (gitt at forkravet holdt). **Leverandørens** (implementasjonens) ansvar.

- Hoare: $Q$ i $\{P\}\,A\,\{Q\}$
- JML: `//@ ensures`
- Refinement: relasjonen etter `|` i `v := v' | rel`

## Sterkere etterkrav = bedre implementasjon
Hvis koden lover **mer** enn spesifikasjonen, er den fortsatt korrekt. Se [[Strengthen postcondition]].

> [!example] Spesifikasjon: $y' < x$. Kode: $y' = x - 3$.
> $y' = x - 3 \Rightarrow y' < x$ ✔ – koden er mer presis enn krevd.

## Se også
[[Precondition]] · [[Invariant]]
