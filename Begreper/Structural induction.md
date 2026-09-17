---
aliases: [strukturell induksjon, induksjon over strenger, induction on structures]
tags: [begrep, tema/02]
---
# Structural induction (strukturell induksjon)

> [!abstract] Kort sagt
> Induksjon over **rekursivt definerte strukturer** (strenger, trær, regex) i stedet for tall. Følg definisjonen: bevis for grunntilfellene, og vis at hver byggeregel bevarer egenskapen.

## For [[String|strenger]]
Strenger bygges av $\varepsilon$ og $s \circ a$ (legg bokstav $a$ bakerst). Da:
1. **Base:** vis $P(\varepsilon)$.
2. **Antagelse:** $P(t)$ for en streng $t$.
3. **Steg:** vis $P(t \circ a)$ for vilkårlig bokstav $a$.

## For regex
Base: $\varepsilon$ og enkeltbokstaver $a$. Steg: $r|s$, $rs$, $r^*$.

> [!example] Eksamen 2025: $l(D(s)) = 2\cdot l(s)$
> Definisjoner: $l(\varepsilon)=0$, $l(s\circ a) = l(s)+1$, $D(\varepsilon)=\varepsilon$, $D(s\circ a) = (D(s)\circ a)\circ a$.
> - **Base:** $l(D(\varepsilon)) = l(\varepsilon) = 0 = 2\cdot 0 = 2\cdot l(\varepsilon)$
> - **Steg:**
> $$\begin{aligned}l(D(t\circ a)) &= l((D(t)\circ a)\circ a) && D.2\\ &= l(D(t)\circ a) + 1 && l.2\\ &= l(D(t)) + 1 + 1 && l.2\\ &= 2\,l(t) + 2 && \text{ind. antagelse}\\ &= 2\,(l(t)+1) = 2\, l(t\circ a) && l.2\end{aligned}$$

## Se også
[[Mathematical induction]] · [[String]] · [[Recursive definition]]
