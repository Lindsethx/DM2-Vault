---
aliases: [Hamming-vekt, vekt, weight, wt(w), "||w||"]
tags: [begrep, tema/11]
---
# Hamming weight $wt(w)$

> [!abstract] Kort sagt
> Antall **1-ere** i strengen.

- $wt(101101) = 4$
- $wt(000000) = 0$

## Kobling til avstand
$d(v, w) = wt(v + w)$ – avstanden er vekten av XOR-en.

## Hvorfor viktig?
For [[Group code|gruppekoder]]: $d_{min}$ = minste vekt av et **ikke-null** kodeord. Du slipper å sammenligne alle par.

## Se også
[[Hamming distance]] · [[Minimum distance]]
