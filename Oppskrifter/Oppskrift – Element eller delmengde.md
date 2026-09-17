---
tags: [oppskrift, tema/01]
---
# Oppskrift – $\in$ eller $\subseteq$?

**Brukes på:** quiz 1, øving 1. Se [[Element of]] og [[Subset]].

## Steg
1. **Skriv opp elementene i $S$** på én linje, og nummerer dem. Tell krøllparenteser nøye.
2. **For $x\in S$:** står $x$ **nøyaktig** slik på lista? Ja → sann.
3. **For $A\subseteq S$:**
   - Er $A$ en mengde (har krøllparenteser)? Nei → **usann**.
   - Ta **hvert element inni** $A$. Står hvert av dem på lista? Ja → sann.
4. **Antall (ekte) delmengder:** $n$ = antall elementer → $2^n$ ($2^n - 1$ ekte).

> [!example] $S = \{0,\{1\},\{\{2\}\},\{\{\{3\}\}\}\}$
> Elementer: ① $0$ ② $\{1\}$ ③ $\{\{2\}\}$ ④ $\{\{\{3\}\}\}$
>
> | Påstand | Sjekk | Svar |
> |---|---|---|
> | $\{0,1,2,3\}\subseteq S$ | $1\notin S$ | F |
> | $\{0,1,2,3\}\in S$ | ikke på lista | F |
> | $\{0\}\subseteq S$ | $0$ er ① | T |
> | $\{0\}\in S$ | ikke på lista | F |
> | $\{1\}\subseteq S$ | $1$ ikke på lista | F |
> | $\{1\}\in S$ | er ② | T |
>
> Ekte delmengder: $2^4 - 1 = 15$.
