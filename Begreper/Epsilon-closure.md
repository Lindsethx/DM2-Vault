---
aliases: [ε-lukning, epsilon-lukning, ε-closure, epsilon closure, ε-overgang, epsilon-transition, epsilon-overgang]
tags: [begrep, tema/04]
---
# Epsilon-closure (ε-lukning)

> [!abstract] Kort sagt
> $\varepsilon\text{-closure}(q)$ = alle tilstander du kan nå fra $q$ ved **bare** å følge ε-piler (inkludert $q$ selv).

## Slik regner du
1. Start med $\{q\}$.
2. Legg til alle tilstander med ε-pil fra en tilstand i mengden.
3. Gjenta til ingenting nytt kommer til.

> [!example] Eksamen 2023
> NFA-start 1 har ε-piler til 2, 4, 6, 8.
> $\varepsilon\text{-closure}(1) = \{1, 2, 4, 6, 8\}$ → DFA-starttilstand $A$.

## Brukes i
[[Subset construction]]:
- Start: $\varepsilon\text{-closure}(s)$
- Overgang: $T_{DFA}(Q, a) = \varepsilon\text{-closure}\left(\bigcup_{q\in Q} T(q,a)\right)$

> [!warning] Vanligste feil
> Å glemme ε-lukningen **etter** en overgang. Du tar tegnet, *så* følger du alle ε-piler.

## Se også
[[NFA]] · [[Oppskrift – NFA til DFA]]
