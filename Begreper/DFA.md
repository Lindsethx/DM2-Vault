---
aliases: [deterministisk endelig automat, deterministic finite automaton, DFAer]
tags: [begrep, tema/04]
---
# DFA – deterministisk endelig automat

> [!abstract] Kort sagt
> For hver tilstand og hvert tegn finnes **nøyaktig én** (eller ingen = død) neste tilstand. Ingen ε-overganger.

$$T: S \times A \to S$$

## NFA vs DFA

| | NFA | DFA |
|---|---|---|
| Overganger per tegn | 0, 1 eller flere | maks 1 |
| ε-overganger | ja | nei |
| Lett å bygge | ✔ | |
| Lett å kjøre | | ✔ |
| Antall tilstander | få | kan bli opptil $2^n$ |

> [!example] DFA for «slutter på ab»
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> A
>   A --> B: a
>   A --> A: b
>   B --> B: a
>   B --> C: b
>   C --> B: a
>   C --> A: b
>   C --> [*]
> ```
> $A$ = «ingenting nyttig», $B$ = «sist leste var a», $C$ = «sist leste var ab» (slutt).

## Se også
[[Subset construction]] · [[DFA minimization]] · [[NFA]]
