---
aliases: [dekoding med sideklasseledere, coset leaders, sideklasseleder, coset leader, syndromdekoding, decoding table]
tags: [begrep, tema/12]
---
# Coset leader decoding

> [!abstract] Kort sagt
> Del alle $2^n$ strenger i [[Coset|sideklasser]] $e + C$. I hver sideklasse velger du et element med **minst vekt** som *leder* (den mest sannsynlige feilen). Mottar du $r$: finn sideklassen via [[Syndrome|syndromet]], trekk fra lederen.

## Algoritmen
1. Regn $S = Hr^T$.
2. Slå opp lederen $e$ med samme syndrom.
3. Dekod: $c = r + e$.

## Antall sideklasser (Lagrange!)
$$[(\mathbb{Z}/2)^n : C] = \frac{2^n}{2^k} = 2^{n-k}$$
Dette er også antallet mulige syndromer.

## Kan vi rette alle 1-bits-feil?
Vi trenger én sideklasse for «ingen feil» + én for **hver** av de $n$ enkeltbitfeilene:
$$2^{n-k}\ge n + 1$$

> [!example] Eksamen 2024: $n = 5$, $k = 3$
> $2^{5-3} = 4$ sideklasser, men $1 + 5 = 6$ trengs. To enkeltbitfeil må dele sideklasse → kan ikke skilles → kan **ikke** rette alle.

> [!example] Eksamen 2023
> Kolonne 2 og 5 i $H$ er begge $(0,1,0)^T$ → $e_2$ og $e_5$ har samme syndrom → samme sideklasse → alle 1-bits-feil **oppdages** (alle kolonner $\ne 0$), men kan **ikke rettes**.

## Se også
[[Syndrome]] · [[Coset]] · [[Lagrange's theorem]]
