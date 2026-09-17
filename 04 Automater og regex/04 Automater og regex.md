---
tags: [kapittel, tema/04]
aliases: [Kapittel 4, Languages Automata Regular expressions]
---
# 4 · Språk, automater og regulære uttrykk

> [!info] Uke 37 · Grimaldi kap. 6, 7.5 · Quiz 2 · Eksamen oppg. 4
> [[04 Øvingsoppgaver|Øvingsoppgaver]] · [[04 Eksamensoppgaver|Eksamensoppgaver]] · [[04 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Et [[Regular language|regulært språk]] kan beskrives på tre likeverdige måter – og kapittelet handler om å **oversette mellom dem**:

```mermaid
graph LR
  R["Regex"] -->|"Thompson"| N["NFA"]
  N -->|"subset construction"| D["DFA"]
  D -->|"minimering"| M["Minimal DFA"]
  N -->|"state elimination"| R
  D -->|"state elimination"| R
  N <-->|"direkte"| G["Høyreregulær grammatikk"]
```

### Byggeklossene
- [[Alphabet|Alfabet]], [[String|strenger]], [[Language|språk]]
- [[Regular expression|Regex]]: [[Concatenation|konkatenering]], alternativ $|$, [[Kleene star|stjerne]] $^*$
- [[Finite automaton|Endelige automater]]: [[NFA]] (flere valg + ε-piler) og [[DFA]] (nøyaktig ett valg)

### Algoritmene

| Fra → Til | Algoritme | Kjerneidé |
|---|---|---|
| Regex → NFA | [[Thompson's construction]] | lim små NFA-er med ε |
| NFA → DFA | [[Subset construction]] | DFA-tilstand = mengde NFA-tilstander, bruk [[Epsilon-closure]] |
| DFA → mindre DFA | [[DFA minimization]] | partisjoner: slutt / ikke-slutt, splitt til stabilt |
| NFA → regex | [[State elimination]] | fjern tilstander, $R_{in}(R_{loop})^*R_{out}$ |
| Grammatikk ↔ NFA | [[Right-regular grammar]] | $A\to tB$ ⟺ $A\xrightarrow{t}B$ |

### Utenfor det regulære
[[Turing machine|Turingmaskiner]] og [[Halting problem|stoppeproblemet]] var med på eksamen 2021, men er ikke på dagens timeplan.

## Metoder
- [[Oppskrift – Regex til NFA]]
- [[Oppskrift – NFA til DFA]]
- [[Oppskrift – Minimere DFA]]
- [[Oppskrift – NFA til regex]]
- [[Oppskrift – Grammatikk og NFA]]

## På eksamen
Oppgave 4: **NFA → regex** (2021, 2022, 2025), **NFA → DFA + minimer** (2021, 2023), **regex → høyreregulær grammatikk** (2024). Vis **alle steg** – tegn grafen etter hver fjernet tilstand.

> [!tip] Tegne automater i Obsidian
> ````
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> A
>   A --> B: a
>   B --> [*]
> ```
> ````
> `[*] --> A` = start. `B --> [*]` = slutt-tilstand.
