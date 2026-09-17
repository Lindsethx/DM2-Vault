---
tags: [kapittel, tema/05]
aliases: [Kapittel 5, Correct programs]
---
# 5 · Korrekte programmer

> [!info] Uke 38 · Ekstra-materiale (ikke i Grimaldi) · Quiz 2 · Eksamen oppg. 5
> [[05 Øvingsoppgaver|Øvingsoppgaver]] · [[05 Eksamensoppgaver|Eksamensoppgaver]] · [[05 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Hvordan vet du at et program gjør det det skal? [[Program correctness|Korrekthet]] betyr alltid «oppfyller **spesifikasjonen**», så kapittelet handler om to ting: **skrive** presise spesifikasjoner og **vise** at kode oppfyller dem.

### Hvorfor ikke bare teste?
[[Testing]] kan finne feil, men aldri bevise at det ikke finnes flere. For en funksjon med uendelig mange input måtte du testet uendelig mye.

### Tre måter å spesifisere på
1. **[[Linear temporal logic|Temporal logikk (LTL)]]** – egenskaper over tid: $G$ (alltid), $F$ (til slutt), $X$ (neste), $U$ (til).
2. **[[Abstract data type|Interfaces]] + [[JML]]** – `requires` ([[Precondition|forkrav]]) og `ensures` ([[Postcondition|etterkrav]]) på metoder. Eksamen: utvid Peano-interfacet med en ny funksjon.
3. **[[Specification statement|Spesifikasjonssetninger]]** – $\{pre\}\ v := v'\mid rel$. Samme idé som en [[Hoare triple|Hoare-trippel]].

### Refinement: fra spesifikasjon til kode
[[Refinement]] $S\sqsubseteq K$ betyr «$K$ implementerer $S$ korrekt». Du bruker navngitte [[Refinement rules|regler]]:
- [[Weaken precondition|Wep]] – koden tåler mer
- [[Strengthen postcondition|Str]] – koden lover mer
- [[Contract frame|Fra]] – koden endrer færre variabler
- [[Introduce assignment|Ass]] – relasjon → tilordning
- [[Rewrite|Rew]] – bytt uttrykk ved kjent likhet
- [[Introduce IF|InI]] – del i tilfeller

> [!warning] Største felle
> Spesifikasjoner er **parallelle**, kode er **sekvensiell**. Se [[Sequential vs parallel assignment]].

Relatert: [[Invariant]]

## Metoder
- [[Oppskrift – Er koden korrekt (refinement)]]
- [[Oppskrift – JML-utvidelse]]
- [[Oppskrift – Temporal logikk]]

## På eksamen
Oppgave 5: «er koden korrekt? ja → navngi regler, nei → moteksempel» (2023, 2025), **bevis med refinement** (2022), **utvid JML** (2021, 2024), **anvend én regel** (2021).
