---
aliases: [kodeord, kodeordene, code word, C, kode, code]
tags: [begrep, tema/11]
---
# Codeword (kodeord)

> [!abstract] Kort sagt
> En streng i bildet av kodingsfunksjonen: $c = E(w)$. Mengden av alle kodeord kalles $C$.

- $|C| = 2^k$ (én per melding).
- Mottar du en streng som **ikke** er et kodeord → feil oppdaget.
- Mottar du et **annet** kodeord enn det som ble sendt → feilen er uoppdagelig.

## Liste alle kodeord
Gå gjennom alle $2^k$ meldinger (000, 001, …, 111) og regn $E(w)$.

> [!casio] Casio – alle på én gang
> Legg alle meldingene som rader i Mat A ($2^k\times k$), generatormatrisen i Mat B. `Mat A × Mat B` → hver rad er et kodeord (les partall som 0, oddetall som 1). Se [[00 Casio-guide#Kodeteori|Casio-guide]].

## Se også
[[Hamming distance]] · [[Group code]]
