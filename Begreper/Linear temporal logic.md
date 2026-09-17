---
aliases: [LTL, temporal logikk, temporal logic, temporale operatorer, G, F, X, U, R, always, eventually, next, until, releases]
tags: [begrep, tema/05]
---
# Linear temporal logic (LTL)

> [!abstract] Kort sagt
> Logikk om hva som skjer **over tid**. En modell er en uendelig sekvens av tilstander $s_0, s_1, s_2, \dots$

## Operatorene

| Operator | Les | Betyr |
|---|---|---|
| $G\,f$ | *globally* / alltid | $f$ gjelder i **alle** fremtidige tilstander |
| $F\,f$ | *finally* / til slutt | $f$ gjelder i **minst én** fremtidig tilstand |
| $X\,f$ | *next* | $f$ gjelder i **neste** tilstand |
| $f\, U\, r$ | *until* | $f$ gjelder **helt til** $r$ blir sann (og $r$ blir sann) |
| $f\, R\, r$ | *releases* | $r$ må gjelde til og med $f$ blir sann ($f$ «løser ut» $r$); trenger ikke skje |

```
G f:  f f f f f f ...
F f:  . . . f . . ...
X f:  . f . . . . ...
f U r: f f f r . . ...
```

## Oversette norsk → LTL

| Utsagn | Formel |
|---|---|
| Vi kan **alltid** reboote (øving 5) | $G\,F\,\text{reboot}$ – det kommer alltid en ny reboot (et vanlig svar i LTL) |
| Hver forespørsel blir til slutt besvart | $G(\text{req} \Rightarrow F\,\text{grant})$ |
| Aldri rødt og grønt samtidig | $G\,\neg(\text{red}\land\text{green})$ |
| Døra er låst til nøkkelen settes inn | $\text{locked}\ U\ \text{key}$ |
| Etter start kommer init i neste steg | $G(\text{start} \Rightarrow X\,\text{init})$ |

> [!tip] Nyttige par
> - $\neg G f \equiv F \neg f$
> - $\neg F f \equiv G \neg f$
> - $GF f$ = «uendelig ofte», $FG f$ = «til slutt for alltid»

## Se også
[[Oppskrift – Temporal logikk]] · [[Program correctness]]
