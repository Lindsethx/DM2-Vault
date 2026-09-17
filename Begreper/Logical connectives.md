---
aliases: [logiske operatorer, konnektiver, negation, conjunction, disjunction, XOR, negasjon, konjunksjon, disjunksjon, and, or, not, nand]
tags: [begrep, tema/01]
---
# Logical connectives (logiske operatorer)

> [!abstract] Kort sagt
> Byggeklossene i logikk. Hver har en fast regel for når resultatet er sant.

| Symbol | Navn | Sant når … |
|---|---|---|
| $\neg p$ | negasjon (NOT) | $p$ er usann |
| $p \land q$ | konjunksjon (AND) | **begge** er sanne |
| $p \lor q$ | disjunksjon (OR, inklusiv) | **minst én** er sann |
| $p \oplus q$ | XOR | **nøyaktig én** er sann |
| $p \Rightarrow q$ | [[Implication\|implikasjon]] | alltid, **unntatt** $p$=T, $q$=F |
| $p \Leftrightarrow q$ | [[Biconditional\|biimplikasjon]] | $p$ og $q$ har **samme** verdi |
| $p \uparrow q$ | NAND | ikke begge er sanne |

## Presedens (sterkest binding først)
$\neg$ → $\land$ → $\lor$ → $\Rightarrow$ → $\Leftrightarrow$. Ved tvil: sett parenteser.

> [!casio] Casio – regne med 0/1
> Sett T=1, F=0. Da gjelder
> - $\neg p = 1-p$
> - $p \land q = p \cdot q$
> - $p \lor q = p + q - pq$
> - $p \Rightarrow q = 1 - p + pq$
> - $p \Leftrightarrow q = 1-(p-q)^2$
>
> Med lister i STAT-modus får du en hel kolonne i sannhetstabellen på én gang. Se [[00 Casio-guide#Sannhetstabeller med lister|Casio-guide]].

## Se også
[[Truth table]] · [[De Morgan's laws]] · [[Propositional logic]]
