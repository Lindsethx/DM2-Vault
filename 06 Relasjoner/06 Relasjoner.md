---
tags: [kapittel, tema/06]
aliases: [Kapittel 6, Relations]
---
# 6 · Relasjoner

> [!info] Uke 39 · Grimaldi kap. 5, 7.1, 7.4 · Quiz 2 · Eksamen oppg. 6
> [[06 Øvingsoppgaver|Øvingsoppgaver]] · [[06 Eksamensoppgaver|Eksamensoppgaver]] · [[06 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
En [[Relation|relasjon]] på $A$ er bare en mengde par – en delmengde av $A\times A$ ([[Cartesian product]]). Poenget er å klassifisere relasjoner etter fire egenskaper:

| Egenskap | Kort | Typisk moteksempel |
|---|---|---|
| [[Reflexive\|Refleksiv]] | alle $(a,a)$ | $<$ |
| [[Symmetric\|Symmetrisk]] | $(a,b)\Rightarrow(b,a)$ | $\le$ |
| [[Antisymmetric\|Antisymmetrisk]] | begge veier ⇒ like | $=_{\%2}$ |
| [[Transitive\|Transitiv]] | $(a,b),(b,c)\Rightarrow(a,c)$ | «er forelder til» |

Kombinasjonene gir de to viktigste typene:
- **[[Equivalence relation|Ekvivalensrelasjon]]** (R+S+T) – «er lik på en måte». Deler mengden i [[Equivalence class|ekvivalensklasser]] = en [[Partition|partisjon]].
- **[[Partial order|Partiell ordning]]** (R+A+T) – «er mindre enn eller lik på en måte». Er alle par sammenlignbare, er den en [[Total order|total ordning]].

### Matriser
En relasjon på en endelig mengde kan skrives som en [[Relation matrix|relasjonsmatrise]]. Da kan egenskapene sjekkes med [[Transpose|transponering]] og [[Boolean matrix product|boolsk matriseprodukt]] – og kalkulatoren kan hjelpe.

Relatert: [[Lexicographic order]] · [[Least element]] · [[Congruence modulo n]] · [[Neutral element]]

## Metoder
- [[Oppskrift – Relasjonsegenskaper]]
- [[Oppskrift – Ekvivalensklasser og partisjon]]

## På eksamen
Oppgave 6 er **alltid** «er $R$ refleksiv/symmetrisk/antisymmetrisk/transitiv? ekvivalens/ordning?» for en relasjon definert med en formel (2024, 2025), eller «bevis at det er en ekvivalens/partiell ordning» (2021, 2022), eller et bevis om definisjoner (2023). Noen ganger «partisjoner mengden» (2021).

> [!casio] Kalkulator
> Matriseregning for relasjonsmatriser → [[00 Casio-guide#Matriser]]
