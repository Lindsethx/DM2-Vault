---
tags: [cheatsheet, tema/03]
---
# 3 · Cheatsheet – Grammatikker

## Grammatikk = $(T, NT, s, R)$
- $T$ terminaler · $NT$ ikke-terminaler · $s$ start · $R$ regler $(l, r)$
- Venstreside → NT. Første regel → start. $\varepsilon$ → tom høyreside, ikke i $T$.

## EBNF → regler (ny ikke-terminal $X$)

| EBNF | Regler |
|---|---|
| `{ Y }` | $X\to\varepsilon\mid XY$ |
| `{ Y }+` | $X\to Y\mid XY$ |
| `[ Y ]` | $X\to\varepsilon\mid Y$ |
| `A \| B` | to regler |

## Derivasjon
Start → … → streng. **Én** ikke-terminal per steg. Start med toppstrukturen.

## Syntakstre
Rot = start. Indre node + barn = én regel. Blader = strengen.

## Tvetydighet
**Én streng, to forskjellige trær.**
- Samme tre, ulik derivasjon → ikke tvetydig
- Ulike strenger → ikke tvetydig
- Faresignaler: $E\to EOE$, $A\to AA$, valgfri `else`, flere veier til samme ting

## Språk-mønstre

| Regel | Språk |
|---|---|
| $A\to aA\mid\varepsilon$ | $a^n$ |
| $A\to aA\mid a$ | $a^n$, $n\ge1$ |
| $A\to aAb\mid\varepsilon$ | $a^nb^n$ |
| $S\to aSc\mid B$, $B\to bB\mid\varepsilon$ | $a^nb^mc^n$ |
| NT uten grunn-regel | bidrar med ingenting → kanskje $\emptyset$ |

## Chomsky

| Type | Regler | Maskin | Eksempel |
|---|---|---|---|
| 3 | $A\to tB\mid t\mid B\mid\varepsilon$ | DFA/NFA | $a^nb^m$ |
| 2 | $A\to\gamma$ | stakk | $a^nb^n$ |
| 1 | kontekstsensitiv | LBA | $a^nb^nc^n$ |
| 0 | alt | Turing | |
