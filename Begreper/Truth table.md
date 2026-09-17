---
aliases: [sannhetstabell, sannhetstabeller]
tags: [begrep, tema/01]
---
# Truth table (sannhetstabell)

> [!abstract] Kort sagt
> En tabell som viser verdien av en formel for **alle** kombinasjoner av sannhetsverdier. Med $n$ variabler blir det $2^n$ rader.

## Oppsett som i løsningsforslagene
- Rad-mønster: $p$ bytter hver rad (F,T,F,T,…), $q$ hver 2. rad, $r$ hver 4. rad.
- Lag **mellomkolonner** for deluttrykk ($\neg p$, $P_1$, $P_2$, …) – det gir poeng og færre feil.
- Siste kolonne = hele teoremet. Er alle T → [[Tautology|tautologi]] → teoremet er bevist.

> [!example] Mini-eksempel: $p \Rightarrow (p \lor q)$
> | $p$ | $q$ | $p\lor q$ | $p \Rightarrow (p\lor q)$ |
> |---|---|---|---|
> | F | F | F | T |
> | T | F | T | T |
> | F | T | T | T |
> | T | T | T | T |
>
> Alle T → tautologi.

> [!casio] Casio-snarvei
> I STAT: List1 = p, List2 = q, List3 = r (0/1). Skriv formelen i overskriften på en ny liste med 0/1-regning (se [[Logical connectives]]). Alle 1-ere = tautologi. Detaljer i [[00 Casio-guide#Sannhetstabeller med lister|Casio-guide]].

## Se også
[[Oppskrift – Sannhetstabell]] · [[Tautology]] · [[Logical connectives]]
