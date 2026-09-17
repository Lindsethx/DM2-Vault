---
tags: [oppskrift, tema/11]
---
# Oppskrift – Sannsynlighet for feil av vekt $e$

Se [[Error probability]].

## Steg
1. Finn $n$ = lengden på det **overførte** ordet (kodeordet, ikke meldingen!).
2. $P(\text{vekt } e) = \binom{n}{e}p^e(1-p)^{n-e}$.
3. «Minst/høyst»: summer.

> [!example] Øving 11.2: $n = 6$, $p = 0{,}001$
> (a) $\binom61 p(1-p)^5 = 6\cdot 0{,}001\cdot 0{,}999^5\approx 5{,}97\cdot10^{-3}$
> (b) $\binom62 p^2(1-p)^4 = 15\cdot 10^{-6}\cdot 0{,}999^4\approx 1{,}49\cdot 10^{-5}$
> (c) Kodeordene har minste vekt 2 ($100010$, $010001$, $101000$, …) → $d_{min} = 2$ → **ja**, alle 1-bits-feil oppdages.

> [!casio] Casio
> STAT → F5 (DIST) → F5 (BINOMIAL) → F1 (Bpd) → Data: Variable, x = 2, Numtrial = 6, p = 0.001 → CALC.
> Eller RUN-MAT: `6C2×0.001²×0.999^4` (nCr under OPTN → PROB).
