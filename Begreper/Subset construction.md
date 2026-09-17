---
aliases: [delmengdekonstruksjon, NFA til DFA, NFA to DFA, powerset construction, potensmengdekonstruksjon]
tags: [begrep, tema/04]
---
# Subset construction (NFA → DFA)

> [!abstract] Kort sagt
> Hver DFA-tilstand er en **mengde** NFA-tilstander – «alle stedene NFA-en kan være samtidig».

## Algoritmen
1. **Start:** $A = \varepsilon\text{-closure}(s_{NFA})$.
2. For hver ny DFA-tilstand $Q$ og hvert tegn $a$:
   - $\text{move}(Q,a) = $ alle NFA-tilstander du når på $a$ fra en tilstand i $Q$
   - $T(Q, a) = \varepsilon\text{-closure}(\text{move}(Q,a))$
   - Er mengden ny → gi den et navn og legg den i køen. Tom mengde → ingen overgang (død).
3. **Slutt-tilstander:** DFA-tilstander som inneholder minst én NFA-slutt-tilstand.

> [!example] «slutter på ab» (NFA i [[NFA]])
> | DFA | NFA-mengde | a | b | slutt? |
> |---|---|---|---|---|
> | A | {q0} | B | A | |
> | B | {q0,q1} | B | C | |
> | C | {q0,q2} | B | A | ✔ |

> [!tip] Hold orden
> Lag en tabell som over. Skriv NFA-mengden i hver rad – da ser du med en gang om en «ny» mengde faktisk er gammel.

## Se også
[[Oppskrift – NFA til DFA]] · [[Epsilon-closure]] · [[DFA minimization]]
