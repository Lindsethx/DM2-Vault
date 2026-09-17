---
aliases: [utvidet Euklids algoritme, extended Euclid, utvidet euklid, matrisemetoden]
tags: [begrep, tema/02]
---
# Extended Euclidean algorithm (utvidet Euklid)

> [!abstract] Kort sagt
> Finner ikke bare $\gcd(a,b)$, men også heltall $x,y$ med $ax + by = \gcd(a,b)$ ([[Bézout's identity|Bézout]]). Brukes til å finne [[Modular inverse|inverser mod n]].

## Matrisemetoden (som i kursets løsninger)
Start med
$$\left[\begin{array}{cc|c} 1 & 0 & a \\ 0 & 1 & b \end{array}\right]$$
Hver rad betyr: $x \cdot a + y \cdot b = \text{høyre tall}$.
Trekk et multiplum av én rad fra den andre (for å redusere høyre tall, som i Euklid) til høyre side blir gcd.

> [!example] $x\cdot 23 + y \cdot 10 = 1$
> $$\left[\begin{array}{cc|c} 1 & 0 & 23 \\ 0 & 1 & 10 \end{array}\right] \xrightarrow{R_1 - 2R_2} \left[\begin{array}{cc|c} 1 & -2 & 3 \\ 0 & 1 & 10 \end{array}\right] \xrightarrow{R_2 - 3R_1} \left[\begin{array}{cc|c} 1 & -2 & 3 \\ -3 & 7 & 1 \end{array}\right]$$
> Rad 2: $(-3)\cdot 23 + 7 \cdot 10 = 1$ ✔

## Hvorfor matrisen fungerer
Hver radoperasjon bevarer invarianten «$x a + y b = $ høyre tall». Når høyre tall er gcd, har du $x$ og $y$.

> [!tip] Alltid sjekk
> Gang ut $x\cdot a + y\cdot b$ til slutt. Tar 5 sekunder og fanger fortegnsfeil.

## Se også
[[Oppskrift – GCD, LCM og Bézout]] · [[Modular inverse]] · [[RSA]]
