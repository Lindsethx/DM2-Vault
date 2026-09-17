---
aliases: [feilretting, rette feil, correct errors, korrigere, nearest neighbour decoding, nærmeste nabo]
tags: [begrep, tema/11]
---
# Error correction (feilretting)

> [!abstract] Kort sagt
> Koden kan **rette** alle feil av vekt $\le k$ ⟺ $d_{min}\ge 2k + 1$.

## Intuisjon: kuler rundt kodeordene
Tegn en «kule» med radius $k$ rundt hvert kodeord. Hvis kulene ikke overlapper, ligger en mottatt streng med $\le k$ feil i **nøyaktig én** kule → dekod til det kodeordet (nærmeste nabo). Kulene overlapper ikke når avstanden mellom sentrene er $\ge 2k + 1$.

> [!example] Eksamen 2024
> Konstruer $G$ ($3\times6$) som retter alle 1-bits-feil → trenger $d_{min}\ge 3$.

## Se også
[[Error detection]] · [[Coset leader decoding]] · [[Oppskrift – Konstruere G med dmin 3]]
