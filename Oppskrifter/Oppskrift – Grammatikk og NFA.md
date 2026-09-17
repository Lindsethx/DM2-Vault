---
tags: [oppskrift, tema/04]
---
# Oppskrift – Grammatikk ↔ NFA ↔ regex

**Brukes på:** eksamen 2024 oppg. 4, øving 4. Se [[Right-regular grammar]].

## Høyreregulær grammatikk → NFA
1. Hver ikke-terminal = en tilstand. Startsymbol = start.
2. $A\to tB$: pil $A\xrightarrow{t}B$
3. $A\to B$: pil $A\xrightarrow{\varepsilon}B$
4. $A\to t$: pil $A\xrightarrow{t}F$ der $F$ er en ny slutt-tilstand
5. $A\to\varepsilon$: $A$ blir slutt-tilstand (eller $A\xrightarrow{\varepsilon}F$)

> [!example] Øving 4: $S\to A$, $A\to aA\mid B$, $B\to bC$, $C\to\varepsilon\mid cC$
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> S
>   S --> A: ε
>   A --> A: a
>   A --> B: ε
>   B --> C: b
>   C --> C: c
>   C --> [*]
> ```
> Språk: $a^*bc^*$.

## NFA → høyreregulær grammatikk
1. Hver tilstand = ikke-terminal.
2. Pil $A\xrightarrow{t}B$: regel $(A, tB)$
3. Pil $A\xrightarrow{\varepsilon}B$: regel $(A, B)$
4. Slutt-tilstand $A$: regel $(A, )$
5. Skriv 4-tuppelen: $T$ = tegnene, $NT$ = tilstandene, $s$ = start.

## Regex → høyreregulær grammatikk (eksamen 2024)
Gå via NFA: regex → NFA ([[Oppskrift – Regex til NFA]]) → grammatikk (over).

> [!example] $0^*1\mid 1?0\mid(01)^+$ (skissert)
> Tre grener fra $A$ med ε: $B$ (for $0^*1$), $E$ (for $1?0$), $H$ (for $(01)^+$).
> Regler blant annet: $(A,B), (A,E), (A,H), (B,0C), (B,C), (C,1D), (C,B), (D,)$, $(E,1F), (E,F)$ … (se løsningsforslaget for full liste – flere riktige svar finnes).
