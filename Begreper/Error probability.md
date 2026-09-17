---
aliases: [feilsannsynlighet, sannsynlighet for feil, binomisk, binomial, error probabilities]
tags: [begrep, tema/11]
---
# Error probability

> [!abstract] Kort sagt
> Over en [[Binary symmetric channel|binær symmetrisk kanal]] med bitfeil-sannsynlighet $p$ og $n$ bits:
> $$P(\text{nøyaktig } e \text{ feil}) = \binom{n}{e}p^e(1-p)^{n-e}$$

## Spesialtilfeller

| Hendelse | Sannsynlighet |
|---|---|
| ingen feil | $(1-p)^n$ |
| nøyaktig 1 | $n\,p\,(1-p)^{n-1}$ |
| nøyaktig 2 | $\binom n2 p^2(1-p)^{n-2}$ |
| høyst 1 | $(1-p)^n + np(1-p)^{n-1}$ |

## Intuisjon
Velg hvilke $e$ posisjoner som feiler ($\binom ne$ måter), de feiler med $p$ hver, resten går bra med $(1-p)$ hver.

> [!example] Øving 11.2: $n = 6$, $p = 0{,}001$
> - Vekt 1: $6\cdot 0{,}001\cdot 0{,}999^5\approx 0{,}00597$
> - Vekt 2: $15\cdot 0{,}001^2\cdot 0{,}999^4\approx 1{,}49\cdot 10^{-5}$

> [!casio] Casio
> RUN-MAT: `6nCr2` (OPTN → PROB → nCr). Eller STAT → DIST → BINOMIAL → Bpd med $x=2$, $N=6$, $p=0.001$.

## Se også
[[Binary symmetric channel]] · [[Oppskrift – Feilsannsynlighet]]
