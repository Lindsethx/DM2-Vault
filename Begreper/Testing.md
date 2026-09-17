---
aliases: [testing, tester, test, uttømmende testing, exhaustive testing]
tags: [begrep, tema/05]
---
# Testing

> [!abstract] Kort sagt
> «Testing kan vise at det finnes feil, men aldri at det ikke finnes feil» (Dijkstra).

## Hvorfor holder ikke testing?
For å *garantere* korrekthet måtte du testet **alle** mulige input. For de fleste funksjoner er det uendelig mange (eller astronomisk mange).

> [!example] Øving 5: Fibonacci
> «Hvor mange tester trenger du for å sikre korrekthet?»
> Svar: i prinsippet **uendelig mange** (én per $n \in \mathbb{N}$). Med 32-bits `int` er det endelig, men altfor mange i praksis. Testing alene kan ikke sikre korrekthet – du trenger et bevis (f.eks. induksjon over den rekursive definisjonen) eller refinement.

## Se også
[[Program correctness]]
