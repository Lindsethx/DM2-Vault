---
aliases: [forkrav, prebetingelse, pre, precondition, requires, forutsetning]
tags: [begrep, tema/05]
---
# Precondition (forkrav)

> [!abstract] Kort sagt
> Det som må være sant **før** koden kjøres. **Klientens** (den som kaller) ansvar.

- I Hoare-trippel: $P$ i $\{P\}\,A\,\{Q\}$
- I JML: `//@ requires`
- I refinement: `{pre}` foran en spesifikasjon

## Svakere forkrav = bedre implementasjon
En implementasjon som tåler **mer** (svakere forkrav) er fortsatt korrekt. Kode med `{x ≥ 3}` implementerer spesifikasjon med `{x ≥ 30}`, fordi $x\ge 30 \Rightarrow x \ge 3$. Se [[Weaken precondition]].

> [!warning] Motsatt vei er feil
> Kode med *sterkere* forkrav (f.eks. `{x ≥ 50}` for spes `{x ≥ 30}`) garanterer ingenting for $x = 40$.

## Se også
[[Postcondition]] · [[Hoare triple]]
