---
tags: [oppskrift, tema/02, tema/09]
---
# Oppskrift – GCD, LCM og Bézout

Se [[GCD]], [[LCM]], [[Extended Euclidean algorithm]], [[Bézout's identity]].

## A. Primfaktorisering (små tall, «find the prime representation»)
1. Faktoriser begge.
2. gcd: felles primtall, **laveste** potens.
3. lcm: alle primtall, **høyeste** potens.

## B. Euklid (store tall)
$a = qb + r$ → fortsett med $(b, r)$. Siste ikke-null rest = gcd. $\operatorname{lcm} = ab/\gcd$.

## C. Utvidet Euklid (når du trenger $x, y$ eller en invers)
1. Skriv $\left[\begin{array}{cc|c}1&0&a\\0&1&b\end{array}\right]$.
2. $q = \lfloor\text{stor}/\text{liten}\rfloor$ av tallene i høyre kolonne. Trekk $q\cdot$(raden med det lille tallet) fra raden med det store.
3. Gjenta til en rad har $\gcd$ i høyre kolonne (neste steg ville gitt 0).
4. Den raden $[x\ y\mid g]$ betyr $xa + yb = g$. **Sjekk ved å gange ut.**

> [!example] $26x + 11y = 1$
> | $x$ | $y$ | rest | operasjon |
> |---|---|---|---|
> | 1 | 0 | 26 | |
> | 0 | 1 | 11 | |
> | 1 | −2 | 4 | $R_1 - 2R_2$ |
> | −2 | 5 | 3 | $R_2 - 2R_3$ |
> | 3 | −7 | 1 | $R_3 - R_4$ |
>
> $3\cdot 26 - 7\cdot 11 = 78 - 77 = 1$ ✔

> [!casio] Casio
> - `GCD(468,663)`, `LCM(468,663)` gir svaret direkte (OPTN → NUM).
> - `Int÷` gir $q$ i hvert Euklid-steg, `Rmdr` gir resten.
> - Sjekk $x,y$: skriv `3×26-7×11`.
