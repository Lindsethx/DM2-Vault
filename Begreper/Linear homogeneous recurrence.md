---
aliases: [lineær homogen rekurrens, homogen rekurrens, linear homogeneous, homogen]
tags: [begrep, tema/07]
---
# Linear homogeneous recurrence (orden 2)

> [!abstract] Kort sagt
> $$A\,a_n + B\,a_{n-1} + C\,a_{n-2} = 0$$
> Løses ved å gjette $a_n = r^n$, som gir den [[Characteristic equation|karakteristiske ligningen]] $Ar^2 + Br + C = 0$.

## Hvorfor $r^n$?
Setter du $a_n = r^n$ inn: $Ar^n + Br^{n-1} + Cr^{n-2} = 0$. Del på $r^{n-2}$: $Ar^2 + Br + C = 0$. Hver rot gir en løsning, og **summer av løsninger er løsninger** (linearitet).

## Tre tilfeller

| Røtter | Generell løsning | Note |
|---|---|---|
| $r_1\ne r_2$ reelle | $c_1 r_1^n + c_2 r_2^n$ | [[Distinct roots case]] |
| $r_1 = r_2 = r$ | $c_1 r^n + c_2\, n\, r^n$ | [[Repeated root case]] |
| $k e^{\pm i\theta}$ | $k^n(c_1\cos n\theta + c_2\sin n\theta)$ | [[Complex roots case]] |

> [!warning] Fortegn
> Skriv alltid om til «$= 0$»-form først. $a_n = 5a_{n-1} - 6a_{n-2}$ blir $a_n - 5a_{n-1} + 6a_{n-2} = 0$ → $r^2 - 5r + 6 = 0$.

## Se også
[[Recurrence relation]] · [[Non-homogeneous recurrence]]
