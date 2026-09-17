---
tags: [kapittel, tema/03]
aliases: [Kapittel 3, Grammars]
---
# 3 · Grammatikker

> [!info] Uke 36 · Ekstra-materiale (ikke i Grimaldi) · Quiz 1 · Eksamen oppg. 3
> [[03 Øvingsoppgaver|Øvingsoppgaver]] · [[03 Eksamensoppgaver|Eksamensoppgaver]] · [[03 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
En [[Grammar|grammatikk]] er en oppskrift for å **generere** strenger. Den består av [[Terminal and nonterminal|terminaler]] (ekte tegn), ikke-terminaler (plassholdere), et startsymbol og [[Production rule|regler]]. Det er slik programmeringsspråk defineres – og slik en parser vet hva `1+2*3` betyr.

### Fire ferdigheter du må ha
1. **Oversette** mellom [[EBNF]] (kompakt, med `{ }`, `[ ]`) og **4-tuppel** $(T, NT, s, R)$.
2. **Lage en [[Derivation|derivasjon]]**: startsymbol → … → streng, én ikke-terminal per steg.
3. **Tegne et [[Syntax tree|syntakstre]]** – og gå fra tre til derivasjon eller grammatikk.
4. **Avgjøre [[Ambiguity|tvetydighet]]**: finnes en streng med to forskjellige trær?

### Hvilket språk?
Gitt en grammatikk, beskriv [[Language|språket]] den genererer ($a^nb^m$, $a^nb^mc^n$, …). Og omvendt: skriv en grammatikk for et gitt språk. [[Chomsky hierarchy|Chomsky-hierarkiet]] sier hvor mye kraft du trenger:
- $a^nb^m$ → [[Right-regular grammar|regulær]] (type 3)
- $a^nb^mc^n$ → [[Context-free grammar|kontekstfri]] (type 2)
- $a^nb^nc^n$ → kontekstsensitiv (type 1)

Relatert: [[Empty string]] · [[Operator precedence and associativity]]

## Metoder
- [[Oppskrift – EBNF til 4-tuppel]]
- [[Oppskrift – Derivasjon og syntakstre]]
- [[Oppskrift – Sjekke tvetydighet]]
- [[Oppskrift – Hvilket språk genererer grammatikken]]

## På eksamen
Oppgave 3: derivasjon + tvetydighet (2022, 2024, 2025), derivasjon fra tre + grammatikk fra tre (2021, 2023), EBNF → 4-tuppel (2021).

> [!casio] Kalkulator
> Ingen direkte bruk. Bruk tida på å tegne trær ryddig.
