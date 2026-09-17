---
aliases: [tallbase, tallsystem, base, grunntall, binær, oktal, heksadesimal, number bases, radix]
tags: [begrep, tema/02]
---
# Number base (tallbase)

> [!abstract] Kort sagt
> I base $b$ betyr sifrene potenser av $b$: $(d_k \dots d_1 d_0)_b = d_k b^k + \dots + d_1 b + d_0$. Sifrene går fra $0$ til $b-1$.

## Fra base 10 til base $b$ – gjentatt divisjon
Del på $b$, noter resten, fortsett med kvotienten. Les restene **nedenfra og opp**.

> [!example] $123_{10}$ til base 8
> | Divisjon | Kvotient | Rest |
> |---|---|---|
> | 123 ÷ 8 | 15 | **3** |
> | 15 ÷ 8 | 1 | **7** |
> | 1 ÷ 8 | 0 | **1** |
>
> Les opp: $123_{10} = 173_8$. Sjekk: $1\cdot 64 + 7 \cdot 8 + 3 = 123$ ✔

> [!example] $123_{10}$ til base 15
> $123 = 8 \cdot 15 + 3$ → $83_{15}$.

## Fra base $b$ til base 10
Gang ut: $2A_{16} = 2\cdot 16 + 10 = 42$.

## «Finn en base der alderen din er 13»
$13_b = b + 3$. Er du 24, er $b = 21$.

> [!casio] Casio
> - Base 2, 8, 16: RUN-MAT → SHIFT MENU (SET UP) → *Mode* → Bin/Oct/Hex. Skriv tallet med `d`-prefiks, EXE.
> - Andre baser: bruk `Int÷` og `Rmdr` for hvert steg i tabellen over.
> Se [[00 Casio-guide#Tallbaser|Casio-guide]].

## Se også
[[Division algorithm]] · [[Oppskrift – Tallbaser]]
