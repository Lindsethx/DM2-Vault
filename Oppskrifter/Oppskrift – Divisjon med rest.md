---
tags: [oppskrift, tema/02]
---
# Oppskrift – Divisjon med kvotient og rest

Se [[Division algorithm]].

## Steg
1. Regn $a/d$ som desimaltall.
2. $q$ = rund **ned** (mot $-\infty$). For negative tall betyr det *lenger fra null*: $-3{,}4\to -4$.
3. $r = a - d\cdot q$.
4. Sjekk $0\le r< d$. Er $r < 0$: trekk 1 fra $q$ og legg $d$ til $r$.

> [!example] $-2453$ delt på $185$
> $-2453/185\approx -13{,}26\Rightarrow q = -14$, $r = -2453 + 185\cdot 14 = -2453 + 2590 = 137$ ✔

> [!casio] Casio – test oppførselen først!
> `-2453 Int÷ 185` og `-2453 Rmdr 185`. Riktig svar er $-14$ og $137$. Viser kalkulatoren $-13$ og $-48$, runder den mot null – da justerer du: $q-1$, $r+185$.
> `MOD(-2453,185)` kan gi riktig positiv rest direkte – test også den.
