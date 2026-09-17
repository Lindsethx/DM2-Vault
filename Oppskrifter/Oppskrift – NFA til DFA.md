---
tags: [oppskrift, tema/04]
---
# Oppskrift – NFA → DFA (subset construction)

**Brukes på:** eksamen 2021 og 2023 oppg. 4/5, øving 4. Se [[Subset construction]] og [[Epsilon-closure]].

## Steg
1. **Starttilstand:** $A = \varepsilon$-closure(NFA-start). Skriv mengden.
2. **Lag en tabell** med kolonner: DFA-navn | NFA-mengde | ett felt per tegn | slutt?
3. **For hver rad og hvert tegn $a$:**
   1. *move*: samle alle NFA-tilstander du når med **én** $a$-pil fra en tilstand i mengden.
   2. *closure*: legg til alt som nås med ε-piler.
   3. Finnes mengden fra før? Bruk det navnet. Ny? Gi ny bokstav og ny rad. Tom? «–» (død).
4. **Slutt-tilstander:** DFA-tilstander som inneholder minst én NFA-slutt. Flere slutt-typer? Den med **høyest prioritet** vinner.
5. **Tegn DFA-en.**

> [!example] Eksamen 2023 (resultat)
> | DFA | NFA-mengde | 1 | 2 | slutt |
> |---|---|---|---|---|
> | A | {1,2,4,6,8} | B | C | – |
> | B | {2,3,8,9} | B | D | Acc1 |
> | C | {4,5,6,7} | E | C | Acc2 |
> | D | {8,9} | D | D | Acc1 |
> | E | {6,7} | E | E | Acc2 |

> [!example] Øving 4 – kw/sp/nu (prioritet kw > sp > nu)
> | DFA | (kw, sp, nu) | 1 | 2 | 3 | 4 | token |
> |---|---|---|---|---|---|---|
> | S0 | start | N | P2 | N | K1 | – |
> | K1 | «4» | N | K2 | N | P | nu |
> | K2 | «42» | N | K3 | N | N | **kw** |
> | K3 | «422» | N | N | N | N | **kw** |
> | P | «44…4» | N | P2 | N | P | nu |
> | P2 | «4…42» eller «2» | N | N | N | N | **sp** |
> | N | resten | N | N | N | N | nu |
>
> «42» passer både kw og sp → kw vinner. «442» → sp. «4» → nu.

## Feller
- Glemme ε-closure **etter** hver overgang.
- Glemme at samme NFA-mengde = samme DFA-tilstand.
- Feil prioritet ved flere slutt-typer.
