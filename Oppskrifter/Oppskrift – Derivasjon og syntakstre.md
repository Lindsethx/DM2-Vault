---
tags: [oppskrift, tema/03]
---
# Oppskrift – Derivasjon og syntakstre

**Brukes på:** eksamen oppg. 3 (hvert år). Se [[Derivation]] og [[Syntax tree]].

## A. Finn en derivasjon for en streng
1. **Toppstrukturen:** hvilken regel deler strengen på øverste nivå? (Et `*`, `=`, `?:`, …)
2. Bruk den regelen først fra startsymbolet.
3. Erstatt **én ikke-terminal per steg**. Venstre-først er ryddigst.
4. For kjeder (`a+b+c`): bruk den rekursive regelen gjentatte ganger og «skrell av» ett ledd om gangen.
5. Siste steg: bare terminaler.

> [!example] `k+n+q*q` med `T → K | T*T | ε`, `K → R | R+K`, `R → n|q|c|o|b|k|ε`
> $T\Rightarrow T{*}T\Rightarrow K{*}T\Rightarrow R{+}K{*}T\Rightarrow R{+}R{+}K{*}T\Rightarrow R{+}R{+}R{*}T\Rightarrow R{+}R{+}R{*}K$
> $\Rightarrow R{+}R{+}R{*}R\Rightarrow k{+}R{+}R{*}R\Rightarrow k{+}n{+}R{*}R\Rightarrow k{+}n{+}q{*}R\Rightarrow k{+}n{+}q{*}q$

## B. Tegn syntakstreet
1. Rot = startsymbolet.
2. For hvert derivasjonssteg: gi den erstattede noden barn = høyresiden.
3. Bladene lest venstre→høyre skal gi strengen.

## C. Derivasjon fra et gitt tre
Gå ovenfra og ned. Hver indre node = én regelanvendelse. Skriv strengen etter hvert steg.

## D. Grammatikk fra et gitt tre (eksamen 2023)
For hver indre node: regel `node → barn1 barn2 …`. Samle unike regler. Startsymbol = rot. Terminaler = blader.

> [!tip] Mermaid i Obsidian
> Vil du tegne trær i notatene: bruk
> ````
> ```mermaid
> graph TD
>   E --> E1[E]
>   E --> O
>   E --> E2[E]
> ```
> ````
