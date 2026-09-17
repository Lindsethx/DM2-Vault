---
aliases: [paritetsbit, paritet, parity, paritetssjekk, sjekkbit, check bit]
tags: [begrep, tema/11]
---
# Parity bit (paritetsbit)

> [!abstract] Kort sagt
> Ekstra bit = summen (mod 2) av utvalgte meldingsbits. Gjør at summen blir partall.

> [!example] Én paritetsbit
> $E(w_1w_2) = w_1w_2x$ med $x = w_1 + w_2\bmod 2$.
> Kodeord: $000, 011, 101, 110$ – alle har partall antall 1-ere.
> Én flippet bit → oddetall 1-ere → oppdaget. $d_{min} = 2$.

## Flere paritetsbits
Med flere sjekkbits over ulike delmengder kan du få $d_{min} = 3$ og rette feil. Hver sjekkbit tilsvarer en kolonne i $A$-delen av [[Generator matrix|$G = [I_k \mid A]$]].

## Se også
[[Encoding function]] · [[Generator matrix]]
