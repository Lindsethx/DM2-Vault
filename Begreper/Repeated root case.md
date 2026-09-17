---
aliases: [dobbelrot, dobbel rot, repeated root, sammenfallende røtter]
tags: [begrep, tema/07]
---
# Repeated root case (dobbelrot)

> [!abstract] Kort sagt
> $r_1 = r_2 = r$ ⇒ $a_n = c_1 r^n + c_2\, n\, r^n = (c_1 + c_2 n)\,r^n$

## Hvorfor ekstra $n$?
Med bare $c\,r^n$ har du én konstant, men du trenger to (to startverdier). $n r^n$ er den andre, uavhengige løsningen.

> [!example] Eksamen 2024: $a_n - 4a_{n-1} + 4a_{n-2} = 0$, $a_0 = 0$, $a_1 = 1$
> 1. $r^2 - 4r + 4 = (r-2)^2 = 0 \Rightarrow r = 2$ (dobbel)
> 2. $a_n = A\,2^n + B\,n\,2^n$
> 3. $a_0 = A = 0$. $a_1 = 2B = 1 \Rightarrow B = 1/2$
> 4. $a_n = \tfrac12 n 2^n = n\,2^{n-1}$

## Se også
[[Distinct roots case]] · [[Characteristic equation]]
