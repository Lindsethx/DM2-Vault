---
tags: [kapittel, tema/11]
aliases: [Kapittel 11, Coding theory]
---
# 11 · Kodeteori

> [!info] Uke 45 · Grimaldi kap. 16.5–16.6 · Quiz 4 · Eksamen oppg. 11
> [[11 Øvingsoppgaver|Øvingsoppgaver]] · [[11 Eksamensoppgaver|Eksamensoppgaver]] · [[11 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Når bits sendes over en støyende kanal ([[Binary symmetric channel]]), flippes noen. Kodeteori handler om å legge til **redundans** så mottakeren kan **oppdage** – og kanskje **rette** – feil.

### Oppskriften
1. En [[Encoding function|kodingsfunksjon]] $E$ gjør $k$ meldingsbits om til $n$ bits. Resultatene er [[Codeword|kodeord]].
2. Avstanden mellom kodeord måles med [[Hamming distance|Hamming-avstand]]; [[Hamming weight|vekt]] = antall 1-ere.
3. [[Minimum distance|Minimumsavstanden]] $d_{min}$ bestemmer alt:
   - [[Error detection|oppdage]] alle feil av vekt $\le d_{min} - 1$
   - [[Error correction|rette]] alle feil av vekt $\le\lfloor(d_{min}-1)/2\rfloor$

### Intuisjon
Kodeordene er «lovlige posisjoner» i et rom av alle bitstrenger. Jo lengre fra hverandre de ligger, jo flere flipp må til før man havner på feil kodeord – og jo lettere er det å gjette hvilket kodeord som var meningen.

### Sannsynlighet
Hvor sannsynlig er en feil av vekt $e$? Binomisk: [[Error probability]].

Relatert: [[Parity bit]]

## Metoder
- [[Oppskrift – Kodeord og d_min]]
- [[Oppskrift – Feilsannsynlighet]]

## På eksamen
Kodeteori er oppgave 11–12. Kapittel 11 alene: «hvilken maksimal vekt kan vi oppdage for $E_1$ og $E_2$?» (2021). De fleste oppgavene bruker [[12 Gruppekoder|generatormatriser]].

> [!casio] Kalkulator
> Alle kodeord på én gang med matriseprodukt, binomisk sannsynlighet → [[00 Casio-guide#Kodeteori]]
