---
aliases: [minimumsavstand, d_min, dmin, l_min, minste avstand, minimum distance]
tags: [begrep, tema/11, tema/12]
---
# Minimum distance $d_{min}$

> [!abstract] Kort sagt
> Minste [[Hamming distance|Hamming-avstand]] mellom to **forskjellige** kodeord. Avgjør hvor mange feil koden kan oppdage og rette.

| $d_{min}$ | Oppdager opptil | Retter opptil |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 4 | 2 |
| $d$ | $d - 1$ | $\lfloor (d-1)/2\rfloor$ |

## Finne $d_{min}$
- **Generelt:** sjekk alle $\binom{2^k}{2}$ par.
- **[[Group code|Gruppekode]]** (f.eks. fra [[Generator matrix|generatormatrise]]): $d_{min}$ = **minste vekt av ikke-null kodeord**. Mye raskere!

> [!example] Øving 12.2
> $C = \{000000, 000100, 000010, 101000, 101010, 000110, 101100, 101110\}$.
> Lukket under XOR → gruppekode. Minste ikke-null vekt: $wt(000100) = 1$ → $d_{min} = 1$ → oppdager feil av vekt $\le 0$. Så $k = 0$.

## Se også
[[Error detection]] · [[Error correction]] · [[Oppskrift – Kodeord og d_min]]
