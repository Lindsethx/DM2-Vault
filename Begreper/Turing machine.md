---
aliases: [Turingmaskin, TM, turing-maskin]
tags: [begrep, tema/04]
---
# Turing machine (Turingmaskin)

> [!abstract] Kort sagt
> En automat med et **uendelig bånd** den kan lese, skrive og flytte seg på. Den sterkeste maskinmodellen (type 0).

> [!info] Pensumstatus
> Dukket opp på eksamen 2021 (oppg. 7–8), men står ikke på dagens timeplan. Kjekt å kunne det enkle, ikke bruk mye tid.

## Tabellform
Hver rad: `(nåværende tilstand, leser) → (skriver, flytter L/R, neste tilstand)`

> [!example] Eksamen 2021: gå til siste 1-er
> | Current | In | Out | Move | Next |
> |---|---|---|---|---|
> | 0 | 1 | 1 | R | 0 |
> | 0 | 0 | 0 | L | stop |
>
> Gå til høyre så lenge du ser 1. Ser du 0, gå ett steg tilbake og stopp.

## Se også
[[Halting problem]] · [[Chomsky hierarchy]]
