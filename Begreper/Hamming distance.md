---
aliases: [Hamming-avstand, avstand, distance, d(v,w)]
tags: [begrep, tema/11]
---
# Hamming distance $d(v,w)$

> [!abstract] Kort sagt
> Antall posisjoner der $v$ og $w$ er **forskjellige**.

> [!example] $d(110010,\ 011011)$
> ```
> 1 1 0 0 1 0
> 0 1 1 0 1 1
> ≠ = ≠ = = ≠   → 3
> ```

## Egenskaper (det er en metrikk)
- $d(v,w)\ge 0$, og $= 0$ ⟺ $v = w$
- $d(v,w) = d(w,v)$
- Trekantulikheten: $d(u,w)\le d(u,v) + d(v,w)$

## Intuisjon
Antall bit-flipp som trengs for å gjøre $v$ om til $w$.

## Se også
[[Minimum distance]] · [[Hamming weight]]
