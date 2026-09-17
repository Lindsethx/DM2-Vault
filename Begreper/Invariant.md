---
aliases: [invariant, løkkeinvariant, loop invariant, variant]
tags: [begrep, tema/05]
---
# Invariant

> [!abstract] Kort sagt
> En egenskap som er sann **før og etter** hver utførelse av en operasjon eller løkkekropp.

## Introduce loop (fra cheatsheet)
For å bevise en løkke `while G do body` mot en spesifikasjon trenger du:
1. $\text{pre} \Rightarrow \text{inv}$ (gjelder ved start)
2. $\text{inv} \land \neg G \Rightarrow \text{post}$ (gir etterkravet når løkka stopper)
3. $\text{inv} \land G \Rightarrow E \ge 0$ (variant $E$ er ikke-negativ …)
4. kroppen bevarer inv og **minsker** $E$ (… og krymper → løkka terminerer)

> [!example] Summere $1..n$
> `s := 0; i := 0; while i < n do (i := i+1; s := s+i)`
> Invariant: $s = i(i+1)/2 \land i \le n$. Variant: $n - i$.

## Se også
[[Hoare triple]] · [[Refinement rules]]
