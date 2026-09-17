---
aliases: [Ass, introduce assignment, innfør tilordning]
tags: [begrep, tema/05]
---
# Introduce assignment (Ass)

> [!abstract] Kort sagt
> Når relasjonen *bestemmer* den nye verdien, kan den bli til en vanlig tilordning.
> $$x := x' \mid x' = E \;\sqsubseteq\; x := E$$

> [!example] Eksempel
> `x := x' | x' = x + 3`  [=  `x := x + 3`

Dette er typisk **siste steg** – der spesifikasjonen blir til kjørbar kode.

> [!warning] Krav
> Relasjonen må være på formen $x' = E$ der $E$ bare bruker *gamle* verdier. Har du $x' > 3$, må du først bruke [[Strengthen postcondition|Str]] for å velge en konkret verdi.

## Se også
[[Refinement rules]]
