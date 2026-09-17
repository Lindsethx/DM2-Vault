---
tags: [oppskrift, tema/01]
---
# Oppskrift – Bevis med sannhetstabell

**Brukes på:** eksamen oppg. 1a (hvert år). Se [[Truth table]].

## Steg
1. **Gi navn til deluttrykk.** F.eks. $P_1 = \neg p\lor\neg q$, $P_2 = p\land q\land r$, $P_3 = P_1\Rightarrow P_2$.
2. **Lag kolonner:** variablene først, så hvert deluttrykk i den rekkefølgen du trenger dem, og til slutt hele teoremet.
3. **Fyll rader:** $2^n$ rader. $p$: F T F T …, $q$: F F T T …, $r$: F F F F T T T T.
4. **Regn kolonne for kolonne** (ikke rad for rad – færre slurvefeil).
5. **Konklusjon:** «Siste kolonne er T i alle rader, så teoremet er en tautologi / er bevist.»

## Regler du må ha i fingrene

| | F,F | T,F | F,T | T,T |
|---|---|---|---|---|
| $p\land q$ | F | F | F | T |
| $p\lor q$ | F | T | T | T |
| $p\Rightarrow q$ | T | F | T | T |
| $p\Leftrightarrow q$ | T | F | F | T |

(Kolonneoverskriften er $p,q$.)

> [!casio] Casio – hele kolonnen på én gang
> MENU → STAT. Fyll inn (T=1, F=0):
> - List 1 ($p$): 0,1,0,1,0,1,0,1
> - List 2 ($q$): 0,0,1,1,0,0,1,1
> - List 3 ($r$): 0,0,0,0,1,1,1,1
>
> Gå til overskriften på List 4 og skriv formelen med 0/1-regning, f.eks. for $\neg p\lor\neg q$:
> `(1-List 1)+(1-List 2)-(1-List 1)(1-List 2)` → EXE.
> Oversettelse: $\neg a = 1-a$, $a\land b = ab$, $a\lor b = a+b-ab$, $a\Rightarrow b = 1-a+ab$, $a\Leftrightarrow b = 1-(a-b)^2$.
> **Bruk den til å sjekke** tabellen du skriver for hånd – på eksamen må tabellen stå på arket.

## Typiske feller
- Glemme at $F\Rightarrow$ hva som helst er **T**.
- Bytte om rad-mønsteret midt i tabellen.
- Hoppe over mellomkolonner – gir mindre delpoeng hvis noe går galt.
