---
aliases: [logisk ekvivalens, "≡", ekvivalente formler]
tags: [begrep, tema/01]
---
# Logical equivalence ($\equiv$)

> [!abstract] Kort sagt
> $A \equiv B$ betyr at $A$ og $B$ har **samme sannhetsverdi i alle rader**. Du kan bytte den ene med den andre hvor som helst i et bevis.

## De viktigste ekvivalensene

| Navn | Regel |
|---|---|
| Dobbel negasjon | $\neg\neg A \equiv A$ |
| Idempotens | $A \land A \equiv A$, $A \lor A \equiv A$ |
| Kommutativitet | $A\land B \equiv B \land A$, $A \lor B \equiv B \lor A$ |
| Assosiativitet | $(A\land B)\land C \equiv A \land (B\land C)$ |
| Distributivitet | $A \land (B \lor C) \equiv (A\land B) \lor (A \land C)$ |
| [[De Morgan's laws\|De Morgan]] | $\neg(A\land B) \equiv \neg A \lor \neg B$ |
| Implikasjon | $A \Rightarrow B \equiv \neg A \lor B$ |
| [[Contrapositive\|Kontraposisjon]] | $A \Rightarrow B \equiv \neg B \Rightarrow \neg A$ |
| Absorpsjon | $A \lor (A \land B) \equiv A$ |

> [!tip] Forskjell på $\equiv$ og $\Rightarrow$ i bevis
> $\equiv$ kan brukes begge veier. En *inferens* $\Rightarrow$ (f.eks. conjunctive simplification) går bare én vei.

## Se også
[[Inference rules]] · [[Tautology]]
