---
aliases: [syntakstre, parse tree, parsetre, derivasjonstre, abstract syntax tree]
tags: [begrep, tema/03]
---
# Syntax tree (syntakstre)

> [!abstract] Kort sagt
> Et tre som viser **strukturen** i en derivasjon: roten er startsymbolet, hver indre node er en ikke-terminal, barna er høyresiden av regelen som ble brukt, bladene (lest venstre→høyre) er strengen.

> [!example] `1+2*3` med `E → E O E | num`
> ```mermaid
> graph TD
>   E0[E] --> E1[E]
>   E0 --> O1[O]
>   E0 --> E2[E]
>   E1 --> n1[1]
>   O1 --> p[+]
>   E2 --> E3[E]
>   E2 --> O2[O]
>   E2 --> E4[E]
>   E3 --> n2[2]
>   O2 --> m["*"]
>   E4 --> n3[3]
> ```
> Dette treet betyr $1 + (2\cdot 3)$.

## Fra tre til derivasjon
Erstatt nodene ovenfra og ned, én om gangen. Rekkefølgen er valgfri så lenge du følger treet.

## Fra tre til grammatikk (eksamen 2023)
Hver indre node med barn gir én regel: `forelder → barn1 barn2 …`. Samle alle forskjellige.

## Se også
[[Derivation]] · [[Ambiguity]]
