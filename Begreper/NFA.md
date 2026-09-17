---
aliases: [ikke-deterministisk endelig automat, nondeterministic finite automaton, NFAer]
tags: [begrep, tema/04]
---
# NFA – ikke-deterministisk endelig automat

> [!abstract] Kort sagt
> En automat der en tilstand kan ha **flere** (eller null) overganger på samme tegn, og **ε-overganger** som tas uten å lese noe. Strengen aksepteres hvis **minst én** vei ender i en slutt-tilstand.

$$T: S \times (A \cup \{\varepsilon\}) \to \mathcal{P}(S)$$

## Intuisjon
Tenk at NFA-en «kloner seg» ved hvert valg og prøver alle veier parallelt. Hvis én klon lander i slutt-tilstand, aksepteres strengen.

> [!example] Strenger som slutter på «ab»
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> q0
>   q0 --> q0: a,b
>   q0 --> q1: a
>   q1 --> q2: b
>   q2 --> [*]
> ```
> Fra $q_0$ på «a» kan du enten bli i $q_0$ eller gå til $q_1$ – ikke-determinisme.

## Hvorfor bruke NFA?
- Lett å bygge fra regex ([[Thompson's construction]]) og grammatikk.
- Må gjøres om til [[DFA]] for å kjøres effektivt ([[Subset construction]]).

## Se også
[[DFA]] · [[Epsilon-closure]] · [[Oppskrift – NFA til DFA]]
