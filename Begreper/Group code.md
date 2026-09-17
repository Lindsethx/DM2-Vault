---
aliases: [gruppekode, lineær kode, linear code, gruppekoder]
tags: [begrep, tema/12]
---
# Group code (gruppekode)

> [!abstract] Kort sagt
> En kode der kodeordene $C$ utgjør en **undergruppe** av $((\mathbb{Z}/2)^n, +)$ – altså: summen (XOR) av to kodeord er et kodeord, og nullordet er med.

## Hovedfordelen
$$d_{min} = \min\{wt(c) : c\in C,\ c\ne 0\}$$
**Hvorfor?** $d(c_1,c_2) = wt(c_1 + c_2)$, og $c_1 + c_2\in C$. Så hver avstand er vekten til et ikke-null kodeord.

## Når er en kode en gruppekode?
- Alltid når $E(w) = w\cdot G$ (matrisemultiplikasjon) → [[Generator matrix]].
- Gitt en liste: sjekk at nullordet er med og at summen av to vilkårlige er med.

> [!tip] Skriv det på eksamen
> «Siden koden er gitt ved en generatormatrise, er den en gruppekode, så $d_{min}$ = minste vekt av ikke-null kodeord.» – dette står i alle løsningsforslagene.

## Se også
[[Generator matrix]] · [[Minimum distance]] · [[12 Gruppekoder]]
