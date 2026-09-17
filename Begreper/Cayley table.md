---
aliases: [Cayley-tabell, multiplikasjonstabell, gruppetabell, multiplication table, operasjonstabell]
tags: [begrep, tema/08]
---
# Cayley table (multiplikasjonstabell)

> [!abstract] Kort sagt
> Tabell med $a\cdot b$ i rad $a$, kolonne $b$. Beskriver hele den binære operasjonen.

## Hva tabellen avslører

| Egenskap | Kjennetegn i tabellen |
|---|---|
| [[Neutral element\|Nøytralt element]] | rad (og kolonne) identisk med overskriften |
| [[Inverse element\|Invers]] av $a$ | kolonnen der $e$ står i rad $a$ |
| **Gruppe ⇒ latinsk kvadrat** | hvert element **nøyaktig én gang** i hver rad og kolonne |
| [[Abelian group\|Abelsk]] | symmetrisk om diagonalen |
| [[Order of an element\|Orden]] 2 | $e$ på diagonalen for det elementet |

> [!warning] Latinsk kvadrat er nødvendig, ikke tilstrekkelig
> Står et element to ganger i samme kolonne ($xz = z = yz$), er det **ikke** en gruppe (kansellering gir $x = y$). Men et latinsk kvadrat kan fortsatt mangle assosiativitet.

> [!example] $P_8 = \{1,3,5,7\}$ (eksamen 2021)
> | · | 1 | 3 | 5 | 7 |
> |---|---|---|---|---|
> | 1 | 1 | 3 | 5 | 7 |
> | 3 | 3 | 1 | 7 | 5 |
> | 5 | 5 | 7 | 1 | 3 |
> | 7 | 7 | 5 | 3 | 1 |
>
> Diagonalen er bare 1 → alle $\ne 1$ har orden 2 → ikke syklisk.

## Se også
[[Oppskrift – Er tabellen en gruppe]] · [[Group]]
