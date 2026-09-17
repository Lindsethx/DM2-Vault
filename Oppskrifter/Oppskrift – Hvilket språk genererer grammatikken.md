---
tags: [oppskrift, tema/03]
---
# Oppskrift – Hvilket språk genererer grammatikken?

**Brukes på:** øving 3, quiz 1. Se [[Language]].

## Steg
1. **Start nederst:** beskriv hver ikke-terminal som ikke avhenger av andre.

   | Regelmønster | Språk |
   |---|---|
   | $A\to aA\mid\varepsilon$ | $a^n$, $n\ge0$ |
   | $A\to aA\mid a$ | $a^n$, $n\ge1$ |
   | $A\to aAb\mid\varepsilon$ | $a^nb^n$ |
   | $A\to aAb\mid B$ | $a^n\,L(B)\,b^n$ |

2. **Kombiner** oppover: $S\to ABC$ gir konkatenering.
3. **Slå sammen** eksponenter der det går: $b^n b^m = b^{n+m}$.
4. **Sjekk om språket er tomt:** kan hver ikke-terminal til slutt bli *bare terminaler*? En ikke-terminal der **alle** regler inneholder en ikke-terminal som aldri kan forsvinne, gir ingenting.
5. **Test** med 2–3 korte strenger.

> [!example] Øving 3
> $A\to aAb\mid\varepsilon$ ($a^nb^n$), $B\to bBc\mid\varepsilon$ ($b^mc^m$), $C\to cCd\mid\varepsilon$ ($c^kd^k$)
> $L = \{a^n\,b^{n+m}\,c^{m+k}\,d^k : n,m,k\ge 0\}$

> [!example] Øving 3 (*) – tomt språk
> $s\to ABC$, $A\to AB\mid C$, $B\to bB\mid\varepsilon$, $C\to BC\mid A$
> $A$ og $C$ refererer bare til hverandre (og seg selv) – ingen regel lar dem bli bare terminaler. Derfor kan $s$ aldri avsluttes: $L = \emptyset$.

> [!tip] Quiz-hurtigsjekk
> En gyldig streng inneholder bare terminal-symboler. Stryk svaralternativer med ulovlige tegn først.
