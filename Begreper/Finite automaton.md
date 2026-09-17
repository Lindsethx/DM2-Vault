---
aliases: [endelig automat, automat, automata, tilstandsmaskin, state machine, finite state machine]
tags: [begrep, tema/04]
---
# Finite automaton (endelig automat)

> [!abstract] Kort sagt
> En maskin med endelig mange **tilstander** som leser en streng tegn for tegn og følger **overganger**. Havner den i en **slutt-tilstand** (accepting), aksepteres strengen.

## Formelt: $M = (S, A, T, s, F)$
- $S$ – tilstander
- $A$ – [[Alphabet|alfabet]]
- $T$ – overgangsfunksjon
- $s$ – starttilstand
- $F \subseteq S$ – slutt-tilstander

To varianter: [[NFA]] og [[DFA]]. De gjenkjenner nøyaktig de samme språkene ([[Regular language|regulære]]).

## Lesing av diagram
- Pil inn fra ingenting = start
- Dobbel sirkel = slutt-tilstand
- Merket pil = overgang på det tegnet

## Flere slutt-typer (lexer)
I øving 4 og eksamen 2021/2023 har slutt-tilstandene **navn** (Acc1, Acc2, kw, sp, nu). Hvis en DFA-tilstand inneholder flere, vinner den som kommer **først** i prioritetslista.

## Se også
[[NFA]] · [[DFA]] · [[Subset construction]]
