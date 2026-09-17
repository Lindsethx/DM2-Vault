---
aliases: [biimplikasjon, ekvivalens, "⇔", "↔", iff, hvis og bare hvis]
tags: [begrep, tema/01]
---
# Biconditional ($p \Leftrightarrow q$)

> [!abstract] Kort sagt
> «$p$ hvis og bare hvis $q$». Sann når $p$ og $q$ har **samme** sannhetsverdi.

## Definisjon
$$p \Leftrightarrow q \;\equiv\; (p \Rightarrow q) \land (q \Rightarrow p)$$

## Hvordan bevise en $\Leftrightarrow$
Bevis **begge retninger** hver for seg:
1. Anta venstre side, vis høyre ($\Rightarrow$).
2. Anta høyre side, vis venstre ($\Leftarrow$).
3. Kombiner med «definition of $\Leftrightarrow$».

Dette gjorde løsningsforslaget på eksamen 2025, oppgave 1b.

> [!example] Eksempel
> $(p \land q) \lor (p \land q \land r) \Leftrightarrow (p \land q)$
> - $\Rightarrow$: begge ledd i disjunksjonen gir $p \land q$ ([[Inference rules|conjunctive simplification]]).
> - $\Leftarrow$: $p \land q \Rightarrow (p\land q) \lor \dots$ (disjunctive amplification).

## Se også
[[Implication]] · [[Logical equivalence]]
