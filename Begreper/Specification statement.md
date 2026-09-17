---
aliases: [spesifikasjonssetning, spesifikasjon, specification, frame, ramme, "v := v' | rel", primet variabel]
tags: [begrep, tema/05]
---
# Specification statement

> [!abstract] Kort sagt
> $$\{pre\}\ v := v' \mid rel$$
> «Gitt $pre$, endre variablene i $v$ slik at relasjonen $rel$ mellom gamle og nye verdier holder.»

## Delene

| Del | Betyr |
|---|---|
| `{pre}` | [[Precondition\|forkrav]] |
| `v` | **frame** (ramme): variablene som *får* endres |
| `v'` | nye verdier etter kjøring |
| `rel` | relasjon mellom gamle ($x$) og nye ($x'$) verdier |

> [!example] Eksempler
> - `x := x' | x' = x + 1` – øk x med 1
> - `x,y := x',y' | x' = y ∧ y' = x` – bytt verdiene (parallelt!)
> - `z := z' | z' = abs x` – absoluttverdi

## Implisitt: variabler utenfor rammen endres ikke
Står `x` ikke i rammen, gjelder $x' = x$ automatisk. Det er grunnen til at [[Contract frame]] trengs når kode har mindre ramme enn spesifikasjonen.

> [!warning] Spesifikasjoner er parallelle
> I `x,y := x',y' | x' = x-y ∧ y' = y-x` refererer **begge** til de *gamle* verdiene. Kode som `x := x-y; y := y-x` er sekvensiell og bruker ny `x` i andre linje. Se [[Sequential vs parallel assignment]].

## Se også
[[Refinement]] · [[Refinement rules]]
