---
aliases: [minimering av DFA, minimere DFA, minimize DFA, partisjonering, distinguishable states, skillbare tilstander]
tags: [begrep, tema/04]
---
# DFA minimization (minimering)

> [!abstract] Kort sagt
> Slå sammen tilstander som **oppfører seg likt** for alle fremtidige input. Resultatet er den minste DFA-en for språket.

## Algoritmen (partisjonering)
1. Fjern tilstander som ikke kan nås fra start.
2. $P_0$: del i **slutt** og **ikke-slutt**. (Har du flere slutt-typer som Acc1/Acc2: én gruppe per type.)
3. $P_{k+1}$: innenfor hver gruppe, skill $s$ og $t$ hvis det finnes et tegn $a$ der $T(s,a)$ og $T(t,a)$ havner i **forskjellige grupper** i $P_k$.
4. Stopp når $P_{k+1} = P_k$. Hver gruppe blir én tilstand.

> [!example] Mini-eksempel
> DFA: $A \xrightarrow{a} B$, $A\xrightarrow{b} C$, $B\xrightarrow{a}B$, $B\xrightarrow{b}D$, $C\xrightarrow{a}B$, $C\xrightarrow{b}C$, $D\xrightarrow{a}B$, $D\xrightarrow{b}C$. Slutt: $D$.
> - $P_0 = \{D\},\ \{A,B,C\}$
> - På $b$: $A\to C$ (ikke-slutt), $B\to D$ (slutt), $C\to C$ (ikke-slutt) → skill $B$ ut.
> - $P_1 = \{D\},\{B\},\{A,C\}$
> - $A$ og $C$: på $a$ begge → $B$, på $b$ begge → $C$. Ingen endring → ferdig.
> - Minimal DFA: 3 tilstander, $\{A,C\}$ slått sammen.

## Se også
[[Oppskrift – Minimere DFA]] · [[DFA]]
