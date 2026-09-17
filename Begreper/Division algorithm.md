---
aliases: [divisjonsalgoritmen, divisjon med rest, kvotient og rest, rest, remainder, quotient, mod, modulo, heltallsdivisjon]
tags: [begrep, tema/02]
---
# Division algorithm (divisjon med rest)

> [!abstract] Kort sagt
> For heltall $a$ og $d > 0$ finnes **entydige** $q$ og $r$ med
> $$a = d \cdot q + r, \qquad 0 \le r < d$$
> Resten $r$ er **aldri negativ**.

## Slik finner du $q$
$q = \lfloor a / d \rfloor$ – rund **ned** (mot $-\infty$), aldri mot null.

> [!example] Positiv dividend
> $3201 / 154 \approx 20{,}79$ → $q = 20$, $r = 3201 - 154\cdot 20 = 121$ ✔

> [!example] Negativ dividend – fellen
> $-17 / 5 = -3{,}4$. Runder du mot null ($q=-3$) blir $r = -17 + 15 = -2$ ✘ (negativ).
> Rund ned: $q = -4$, $r = -17 + 20 = 3$ ✔

> [!casio] Casio
> RUN-MAT: `3201 Int÷ 154` → 20 og `3201 Rmdr 154` → 121 (OPTN → CALC).
> **Test før bruk** med negative tall, f.eks. $-2453$ og $185$ (riktig: $q=-14$, $r=137$). Gir kalkulatoren $-48$, må du justere manuelt: $q-1$ og $r+d$.

## Se også
[[Congruence modulo n]] · [[Euclidean algorithm]] · [[Oppskrift – Divisjon med rest]]
