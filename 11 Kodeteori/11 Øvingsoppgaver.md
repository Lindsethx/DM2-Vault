---
tags: [øving, tema/11]
---
# 11 · Øvingsoppgaver – Kodeteori

[[11 Kodeteori|← Teori]] · [[11 Eksamensoppgaver|Eksamensoppgaver]] · [[11 Cheatsheet|Cheatsheet]]

## Oppvarming

### 11.1 Vekt og avstand (lett)
a) $wt(101101)$  b) $d(110010, 011011)$  c) $d(0000, 1111)$

> [!success]- Løsning
> a) 4  b) 3  c) 4

### 11.2 Hva kan koden? (lett)
Fyll inn hvor mange feil som kan oppdages/rettes: $d_{min}$ = 1, 2, 3, 4, 5, 7.

> [!success]- Løsning
> | $d_{min}$ | oppdage | rette |
> |---|---|---|
> | 1 | 0 | 0 |
> | 2 | 1 | 0 |
> | 3 | 2 | 1 |
> | 4 | 3 | 1 |
> | 5 | 4 | 2 |
> | 7 | 6 | 3 |

### 11.3 Tredoblingskode (lett)
$E(w) = www$ for $w\in\{0,1\}$. Kodeord, $d_{min}$, evner? Hvordan dekoder du $101$?

> [!success]- Løsning
> $\{000, 111\}$, $d_{min} = 3$. Oppdager 2, retter 1. $101$ er nærmest $111$ → dekod til $1$.

### 11.4 Paritetskode (middels)
$E(w_1w_2w_3) = w_1w_2w_3x$, $x = w_1 + w_2 + w_3\bmod 2$. $d_{min}$? Kan den oppdage 2 feil?

> [!success]- Løsning
> Alle kodeord har partall vekt; minste ikke-null vekt 2 (f.eks. $1100$). $d_{min} = 2$. Oppdager 1, **ikke** 2: flipp to bits i $0000$ → $1100$, et kodeord.

### 11.5 Sannsynlighet (middels)
$n = 7$, $p = 0{,}01$. a) Ingen feil b) Nøyaktig 1 c) Høyst 1

> [!success]- Løsning
> a) $0{,}99^7\approx 0{,}9321$
> b) $7\cdot0{,}01\cdot0{,}99^6\approx 0{,}0659$
> c) summen $\approx 0{,}9980$
> > [!casio] STAT → DIST → BINOMIAL → Bpd / Bcd med $N = 7$, $p = 0.01$

## Fra øving 11 (kursets oppgaver)

### Ø11.1 List kodeord og $d_{min}$
(a) $E_1(w_1) = w_1w_1$ (b) $E_2(w_1w_2) = w_1w_2x$, $x = w_1 + w_2$ (c) $E_3(w_1w_2w_3) = w_1w_2w_3w_1w_2w_3$

> [!success]- Løsning
> (a) $\{00, 11\}$, $d_{min} = 2$
> (b) $\{000, 011, 101, 110\}$, $d_{min} = 2$
> (c) $\{000000, 001001, 010010, 011011, 100100, 101101, 110110, 111111\}$, $d_{min} = 2$

### Ø11.2 $E(w_1w_2w_3w_4) = w_1w_2w_3w_4xy$, $x = w_1 + w_3$, $y = w_2 + w_4$, $p = 0{,}001$
(a) $P$(feil av vekt 1) (b) $P$(feil av vekt 2) (c) Kan alle 1-bits-feil oppdages?

> [!tip]- Hint
> $n = 6$ (lengden på det som sendes). For (c): finn $d_{min}$.

> [!success]- Løsning
> (a) $6p(1-p)^5\approx 5{,}97\cdot10^{-3}$
> (b) $15p^2(1-p)^4\approx 1{,}49\cdot10^{-5}$
> (c) Ja: $d_{min} = 2$ (f.eks. $100010$). Se [[Oppskrift – Feilsannsynlighet]].
