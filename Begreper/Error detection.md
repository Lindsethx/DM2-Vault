---
aliases: [feildeteksjon, oppdage feil, detect errors, detektere]
tags: [begrep, tema/11]
---
# Error detection (feiloppdagelse)

> [!abstract] Kort sagt
> Koden oppdager **alle** feil av vekt $\le k$ ⟺ $d_{min}\ge k + 1$.

## Intuisjon
En feil er uoppdagelig bare hvis den gjør ett kodeord om til et **annet** kodeord. Det krever minst $d_{min}$ flipp. Færre flipp lander alltid utenfor kodeordene.

> [!example] Eksamen 2025
> $d_{min} = 2$ → alle feil av vekt 1 oppdages, men **ikke** alle av vekt 2.
> Moteksempel: send $000000$, feil $e = 010001$ (et kodeord av vekt 2) → mottatt $010001$, som er et gyldig kodeord.

> [!tip] Moteksempel-mal
> Send nullordet. La feilen være et kodeord med minst vekt. Da mottas et gyldig kodeord.

## Se også
[[Error correction]] · [[Minimum distance]]
