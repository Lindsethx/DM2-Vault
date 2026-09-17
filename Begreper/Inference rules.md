---
aliases: [inferensregler, logiske inferenser, modus ponens, syllogism, hypothetical syllogism, disjunctive syllogism, conjunctive simplification, disjunctive amplification, slutningsregler]
tags: [begrep, tema/01]
---
# Inference rules (inferensregler)

> [!abstract] Kort sagt
> Regler som lar deg gå fra sanne utsagn til nye sanne utsagn. Eksamen gir deg en liste – du må bruke dem riktig og **navngi** hver.

## Reglene fra eksamensarkene

| Navn | Regel | Retning |
|---|---|---|
| Modus ponens | $[(A \Rightarrow B) \land A] \Rightarrow B$ | ⇒ |
| Syllogism (hypothetical) | $[(A\Rightarrow B)\land(B\Rightarrow C)] \Rightarrow (A\Rightarrow C)$ | ⇒ |
| Disjunctive syllogism | $[(A \lor B)\land \neg B] \Rightarrow A$ | ⇒ |
| Conjunctive simplification | $(A \land B) \Rightarrow A$ | ⇒ |
| Disjunctive amplification | $A \Rightarrow (A \lor B)$ | ⇒ |
| «Contraposition» (på arket) | $A \Rightarrow B \equiv \neg A \lor B$ | ≡ |
| Definition of ⇔ | $[(A\Rightarrow B)\land(B \Rightarrow A)] \equiv (A \Leftrightarrow B)$ | ≡ |

Pluss ekvivalensene i [[Logical equivalence]] (kommutativitet, assosiativitet, De Morgan, dobbel negasjon, idempotens).

## Intuisjon
- **Conjunctive simplification:** har du «A og B», har du spesielt A. Du *kaster* informasjon.
- **Disjunctive amplification:** har du A, har du også «A eller hva som helst». Du *legger til* et alternativ.

> [!example] Eksamen 2022 – kjede av steg
> $$\begin{aligned}(p \land \neg q)\land r &\equiv p \land(\neg q \land r) && \text{assoc. } \land\\ &\equiv p \land (r \land \neg q) && \text{komm. } \land\\ &\equiv (p\land r)\land \neg q && \text{assoc. } \land\\ &\Rightarrow p \land r && \text{conj. simpl.}\\ &\Rightarrow (p \land r)\lor q && \text{disj. ampl.}\end{aligned}$$

## Se også
[[Oppskrift – Bevis med inferensregler]] · [[Logical equivalence]] · [[Proof techniques]]
