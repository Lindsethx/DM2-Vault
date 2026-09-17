---
aliases: [periodisk følge, periode, periodic, minste periode]
tags: [begrep, tema/07]
---
# Periodic sequence (periodisk følge)

> [!abstract] Kort sagt
> $a_{n+p} = a_n$ for alle $n$. Den minste slike $p > 0$ er **perioden**.

## Fra komplekse røtter
Med $k = 1$: $a_n = c_1\cos(n\theta) + c_2\sin(n\theta)$. Perioden er minste $p$ med $p\theta$ = heltall $\cdot 2\pi$.

> [!example] Eksamen 2022
> $a_{n+2} - \sqrt3 a_{n+1} + a_n = 0$, $a_0 = 1$, $a_1 = 0$
> $r = \tfrac{\sqrt3}{2}\pm\tfrac i2 = e^{\pm i\pi/6}$ → $a_n = \cos\tfrac{n\pi}{6} - \sqrt3\sin\tfrac{n\pi}{6}$
> Periode: $2\pi/(\pi/6) = 12$.

> [!casio] Casio
> RECUR: $a_{n+2} = \sqrt3\,a_{n+1} - a_n$, $a_0 = 1$, $a_1 = 0$, End = 24. Se at verdiene gjentar seg etter 12 steg.

## Se også
[[Complex roots case]]
