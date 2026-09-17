---
tags: [oppskrift, tema/06]
---
# Oppskrift – Ekvivalensklasser og partisjoner

Se [[Equivalence class]] og [[Partition]].

## Partisjonere en mengde med en relasjon
1. Finn **invarianten** relasjonen sammenligner (rest mod 8, antall primfaktorer, produkt, …).
2. Regn invarianten for hvert element (lag en liste).
3. Grupper elementer med samme verdi.
4. Skriv klassene som mengder. Sjekk at alle elementer er med nøyaktig én gang.

> [!example] Eksamen 2021: antall primfaktorer (med multiplisitet) for 10..40
> | Antall | Klasse |
> |---|---|
> | 1 | {11, 13, 17, 19, 23, 29, 31, 37} |
> | 2 | {10, 14, 15, 21, 22, 25, 26, 33, 34, 35, 38, 39} |
> | 3 | {12, 18, 20, 27, 28, 30} |
> | 4 | {16, 24, 36, 40} |
> | 5 | {32} |

## Partisjon → relasjonsmatrise
1. Velg rekkefølge på elementene.
2. $m_{ij} = 1$ ⟺ element $i$ og $j$ er i samme blokk.
3. Diagonalen er alltid 1, matrisen er symmetrisk.

> [!casio] Rest mod $n$ for mange tall
> STAT: List 1 = `Seq(X,X,-20,20,1)` (OPTN → LIST → Seq). Overskrift List 2: `MOD(List 1,8)`. Sorter (SortA) på List 2 med List 1 som følgeliste. Test at `MOD` gir positiv rest for negative tall.
