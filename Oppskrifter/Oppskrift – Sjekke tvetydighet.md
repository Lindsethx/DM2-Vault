---
tags: [oppskrift, tema/03]
---
# Oppskrift – Er grammatikken tvetydig?

**Brukes på:** eksamen 2022–2025 oppg. 3. Se [[Ambiguity]].

## Steg
1. **Se etter faresignaler:**
   - $A\to A\,x\,A$ eller $A\to A\,A$ (symmetrisk rekursjon)
   - valgfri `else` (dangling else)
   - to ulike veier til samme ting ($A\to B$ og $A\to BB$ og $B\to BB$ …)
2. **Velg kortest mulige streng** som trigger faresignalet (`1+2+3`, `ccc`, `if a then if b then x else y`).
3. **Tegn to forskjellige trær** for strengen.
4. **Konkluder:** «Det finnes en streng med to forskjellige syntakstrær, derfor er grammatikken tvetydig.»

## Vil du vise at den *ikke* er tvetydig?
Argumenter for at hver streng bare kan brytes opp på én måte (f.eks. at hver regel starter med en unik terminal). Dette er sjelden på eksamen – svaret er nesten alltid «ja, tvetydig».

## Feller

| Situasjon | Tvetydig? |
|---|---|
| To derivasjoner, **samme tre** | Nei |
| To trær, **forskjellige strenger** | Nei |
| To trær, **samme streng** | **Ja** |

> [!example] Eksamen 2025, «cc»
> Regler: $A\to B\mid BB$, $B\to C\mid CC$, $C\to c\mid CC$.
> 1. $A\to B\to C\to CC\to cc$
> 2. $A\to B\to CC\to cc$
> 3. $A\to BB\to CB\to \dots\to cc$
> Tre trær → tvetydig. Med startsymbol $C$: bare ett tre for «cc», men «ccc» har to ($C\to CC$ med venstre eller høyre $C$ splittet) → fortsatt tvetydig.
