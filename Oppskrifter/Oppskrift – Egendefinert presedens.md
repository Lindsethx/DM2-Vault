---
tags: [oppskrift, tema/01, tema/03]
---
# Oppskrift – Egendefinert presedens og assosiativitet

**Brukes på:** quiz 1. Se [[Operator precedence and associativity]].

## Steg
1. Skriv opp presedensnivåene fra oppgaven, høyest først.
2. **Høyeste nivå:** sett parenteser rundt hver sammenhengende «boble» av disse operatorene.
3. **Innenfor en boble** med flere like operatorer:
   - venstreassosiativ: $a\circ b\circ c\circ d = ((a\circ b)\circ c)\circ d$
   - høyreassosiativ: $a\circ b\circ c\circ d = a\circ(b\circ(c\circ d))$
4. Regn ut boblene. Gå til neste nivå.
5. Heltallsdivisjon → rund ned. Deling på 0 → «udefinert».

> [!example] $14 * 14 / 14 / 14 * 15$ der $*$ har høyest presedens og $/$ er venstreassosiativ
> 1. $*$-bobler: $(14*14)\ /\ 14\ /\ (14*15) = 196 / 14 / 210$
> 2. $/$ venstre: $(196/14)/210 = 14/210 = 0$ (heltallsdivisjon)

> [!example] $2 - 3 - 4 + 1$ der $+$ har høyest presedens og $-$ er høyreassosiativ
> 1. $+$-boble: $4 + 1 = 5$ → $2 - 3 - 5$
> 2. $-$ høyre: $2 - (3 - 5) = 2 - (-2) = 4$
