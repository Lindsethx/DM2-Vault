---
aliases: [binær symmetrisk kanal, BSC, støyende kanal, noisy channel, kanal]
tags: [begrep, tema/11]
---
# Binary symmetric channel

> [!abstract] Kort sagt
> En kanal som sender bits, der **hver bit** flippes uavhengig med sannsynlighet $p$ – like sannsynlig for 0→1 som 1→0.

- $p$ er liten (f.eks. $0{,}001$).
- En feil beskrives av et **feilmønster** $e$: $r = c + e$ (bitvis XOR). Posisjonene med 1 i $e$ ble flippet.
- **Vekten** av feilen = [[Hamming weight|Hamming-vekten]] til $e$ = antall flippede bits.

## Se også
[[Error probability]] · [[Encoding function]]
