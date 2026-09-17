---
aliases: [programkorrekthet, korrekthet, correctness, korrekt program, correctness approaches, model checking, formal proofs, correct construction]
tags: [begrep, tema/05]
---
# Program correctness (programkorrekthet)

> [!abstract] Kort sagt
> Et program er **korrekt** hvis det oppfyller [[Specification statement|spesifikasjonen]] sin – for **alle** tillatte input. Korrekthet er alltid *relativt til en spesifikasjon*.

## Fem veier til korrekthet (fra forelesningen)

| Metode | Hva | Styrke / svakhet |
|---|---|---|
| **Correct construction** | Bygg programmet fra spesifikasjonen med [[Refinement\|refinement]] | Korrekt per konstruksjon |
| **[[Testing]]** | Kjør på utvalgte input | Finner feil, beviser aldri fravær |
| **Simulation** | Kjør en modell | Som testing |
| **Formal proofs** | Bevis matematisk at kode ⇒ spesifikasjon | Sikkert, men arbeidskrevende |
| **Model checking** | Sjekk automatisk alle tilstander mot egenskaper ([[Linear temporal logic\|LTL]]) | Automatisk, men tilstandseksplosjon |

> [!example] Øving 5: er koden korrekt?
> ```c
> bool and(bool b1, bool b2) { return b1 ? b2 : false; }
> ```
> Sjekk alle 4 tilfeller: $b_1$=F → false ✔; $b_1$=T → $b_2$, som er $T \land b_2$ ✔. Korrekt (mot spesifikasjonen $b_1 \land b_2$).

## Se også
[[Refinement]] · [[Hoare triple]] · [[05 Korrekte programmer]]
