---
aliases: [streng, strenger, strings, ord, word, "s∘a", string over an alphabet, projeksjon, projection]
tags: [begrep, tema/02]
---
# String (streng over et alfabet)

> [!abstract] Kort sagt
> En endelig sekvens av bokstaver fra et [[Alphabet|alfabet]] $A$. Definert rekursivt – slik at vi kan bevise ting med induksjon.

## Definisjon fra kurset
1. $\varepsilon$ (den [[Empty string|tomme strengen]]) er en streng.
2. Hvis $s$ er en streng og $l \in A$, er $s \circ l$ en streng ($l$ lagt til **bakerst**).
3. Det finnes ingen andre strenger.

Strengen «abc» er altså egentlig $((\varepsilon \circ a)\circ b)\circ c$.

## Funksjoner på strenger (rekursivt)
**Lengde:** $l(\varepsilon) = 0$, $l(s \circ a) = l(s) + 1$

**Projeksjon** på $A' \subseteq A$ (behold bare bokstaver fra $A'$):
$P(\varepsilon) = \varepsilon$, $P(s\circ l) = \begin{cases} P(s)\circ l & l \in A' \\ P(s) & \text{ellers}\end{cases}$

> [!example] Projeksjon
> $A' = \{a\}$: $P(\text{abca}) = \text{aa}$, og $P(P(\text{abca})) = P(\text{aa}) = \text{aa}$.
> Øving 2 ber deg bevise $P(P(s)) = P(s)$ med [[Structural induction|strukturell induksjon]] – del steget i to tilfeller: $l \in A'$ og $l \notin A'$.

## Se også
[[Structural induction]] · [[Language]] · [[Kleene star]]
