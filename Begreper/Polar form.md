---
aliases: [polarform, polar form, modulus, argument, absoluttverdi kompleks, Euler-form, e^iθ]
tags: [begrep, tema/07]
---
# Polar form (polarform)

> [!abstract] Kort sagt
> $x + iy = k\,e^{i\theta} = k(\cos\theta + i\sin\theta)$ der $k = |z| = \sqrt{x^2+y^2}$ og $\theta = \arg z$.

## Finne $\theta$ – tegn punktet!

| $z$ | kvadrant | $\theta$ |
|---|---|---|
| $1 + i$ | 1 | $\pi/4$ |
| $-1 + i$ | 2 | $3\pi/4$ |
| $-1 - i$ | 3 | $-3\pi/4$ (= $5\pi/4$) |
| $\tfrac{\sqrt3}{2} + \tfrac12 i$ | 1 | $\pi/6$ |
| $\tfrac12 + \tfrac{\sqrt3}{2} i$ | 1 | $\pi/3$ |
| $i$ | – | $\pi/2$ |

> [!warning] $\arctan(y/x)$ alene er farlig
> $\arctan(1/(-1)) = -\pi/4$, men $-1+i$ har $\theta = 3\pi/4$. Sjekk kvadranten.

## Nyttig: $(ke^{i\theta})^n = k^n e^{in\theta}$
Derfor dukker $k^n$ og $n\theta$ opp i [[Complex roots case|løsningsformelen]].

> [!casio] Casio
> RUN-MAT: OPTN → CPLX → `Abs(-1+i)` → 1.414, `Arg(-1+i)` → 2.356 (i Rad). `i` finner du med SHIFT 0.

## Se også
[[Complex roots case]]
