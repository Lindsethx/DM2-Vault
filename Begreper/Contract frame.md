---
aliases: [Fra, krymp ramme, contract frame, frame rule]
tags: [begrep, tema/05]
---
# Contract frame (Fra)

> [!abstract] Kort sagt
> Hvis relasjonen sier at $x$ ikke endres ($x' = x$), kan du fjerne $x$ fra rammen og erstatte $x'$ med $x$ overalt.
> $$x, v := x', v' \mid rel \land x' = x \;\sqsubseteq\; v := v' \mid rel[x' \backslash x]$$

`rel[x'\x]` = «bytt ut hver $x'$ med $x$ i $rel$».

> [!example] Øving 5
> `x,y,z := x',y',z' | z'=x' ∧ x'=x ∧ y'=x`
> Relasjonen inneholder $x'=x$ → fjern $x$ fra rammen, bytt $x'$ med $x$:
> `y,z := y',z' | z'=x ∧ y'=x`

## Hvorfor dukker den opp på eksamen?
Spesifikasjonen har ofte ramme `x,y`, men koden endrer bare `y`. Da må du (1) bruke [[Strengthen postcondition|Str]] til å legge til $x' = x$, og (2) bruke Fra til å fjerne $x$ fra rammen.

## Se også
[[Refinement rules]] · [[Specification statement]]
