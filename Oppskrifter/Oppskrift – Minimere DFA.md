---
tags: [oppskrift, tema/04]
---
# Oppskrift – Minimere DFA

Se [[DFA minimization]]. Visuell gjennomgang steg for steg: [[Oppskrift – Minimere DFA (visuell)]].

## Steg
1. **Fjern** tilstander som ikke kan nås fra start.
2. **$P_0$:** én gruppe for ikke-slutt, én gruppe **per slutt-type**.
3. **Lag tabell:** for hver tilstand og hvert tegn, skriv **hvilken gruppe** den går til (ikke tilstanden).
4. **Splitt** grupper der medlemmene har forskjellige rader i tabellen.
5. **Gjenta 3–4** med de nye gruppene til ingenting splittes.
6. **Hver gruppe = én tilstand.** Overgangene arves.

> [!example] Eksamen 2023
> $P_0 = \{A\},\ \{B, D\}_{Acc1},\ \{C, E\}_{Acc2}$
>
> | | 1 | 2 |
> |---|---|---|
> | B | {B,D} | {B,D} |
> | D | {B,D} | {B,D} |
> | C | {C,E} | {C,E} |
> | E | {C,E} | {C,E} |
>
> Ingen splitt → minimal DFA: $A$, $BD$ (Acc1), $CE$ (Acc2).
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> A
>   A --> BD: 1
>   A --> CE: 2
>   BD --> BD: 1,2
>   CE --> CE: 1,2
>   BD --> [*]: Acc1
>   CE --> [*]: Acc2
> ```
