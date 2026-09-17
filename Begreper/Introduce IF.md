---
aliases: [InI, introduce if, innfør if, if-regel]
tags: [begrep, tema/05]
---
# Introduce IF (InI)

> [!abstract] Kort sagt
> Del opp i to tilfeller med en betingelse $G$:
> $$\{pre\}\ S \;\sqsubseteq\; \texttt{if } G \texttt{ then } \{G \land pre\}\ S \texttt{ else } \{\neg G \land pre\}\ S$$

Hver gren får et **sterkere forkrav**, som gjør det lettere å finne enkel kode for hver gren.

> [!example] Absoluttverdi (øving 5)
> Spes: `z := z' | z' = abs x`
> 1. InI med $G = (x \ge 0)$:
>    `if x >= 0 then {x>=0} z:=z'|z'=abs x else {x<0} z:=z'|z'=abs x`
> 2. Then-gren: $x\ge 0 \Rightarrow \text{abs } x = x$. Str (eller Rew) → `z:=z'|z'=x` → Ass → `z := x`
> 3. Else-gren: $x < 0 \Rightarrow \text{abs } x = -x$ → `z := -x`
> 4. Resultat: `if x >= 0 then z := x else z := -x`

## Se også
[[Refinement rules]]
