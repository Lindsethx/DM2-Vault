---
aliases: [Thompsons konstruksjon, regex til NFA, regex to NFA, Thompson]
tags: [begrep, tema/04]
---
# Thompson's construction (regex → NFA)

> [!abstract] Kort sagt
> Bygg en NFA **rekursivt** fra regex-en: hver del får en liten NFA med én start ($i$) og én slutt ($f$), og delene limes sammen med ε-piler.

## Byggeklossene

| Regex | NFA-bit |
|---|---|
| $\varepsilon$ | $i \xrightarrow{\varepsilon} f$ |
| $a$ | $i \xrightarrow{a} f$ |
| $r \mid s$ | $i \xrightarrow{\varepsilon} N(r)$ og $i \xrightarrow{\varepsilon} N(s)$, begge $\xrightarrow{\varepsilon} f$ |
| $rs$ | slutten av $N(r)$ = starten av $N(s)$ |
| $r^*$ | $i \xrightarrow{\varepsilon} N(r) \xrightarrow{\varepsilon} f$, $i \xrightarrow{\varepsilon} f$ (hopp over), og $N(r)$-slutt $\xrightarrow{\varepsilon} N(r)$-start (repeter) |

> [!example] $a(b|c)^*$
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> 0
>   0 --> 1: a
>   1 --> 2: ε
>   2 --> 3: b
>   2 --> 4: c
>   3 --> 2: ε
>   4 --> 2: ε
>   2 --> [*]
> ```
> (Litt forenklet – færre ε-piler, men samme språk.)

## Flere token-typer (lexer)
Lag én NFA per kategori og en felles start med ε-piler til hver. Merk slutt-tilstandene med kategorinavnet.

## Se også
[[Regular expression]] · [[NFA]] · [[Oppskrift – Regex til NFA]]
