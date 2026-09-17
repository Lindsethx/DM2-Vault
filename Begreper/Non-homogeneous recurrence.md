---
aliases: [ikke-homogen rekurrens, inhomogen rekurrens, non-homogeneous, nonhomogeneous]
tags: [begrep, tema/07]
---
# Non-homogeneous recurrence (ikke-homogen)

> [!abstract] Kort sagt
> $$A\,a_n + B\,a_{n-1} + C\,a_{n-2} = q(n)$$
> Løsning = **homogen løsning** + **én** [[Particular solution|partikulær løsning]]: $a_n = a_n^{(h)} + a_n^{(p)}$

## Metode
1. Løs den homogene ($q(n) = 0$) → $a_n^{(h)}$ med konstanter.
2. Finn **én** partikulær løsning $a_n^{(p)}$ (gjett form etter $q(n)$, eller oppgaven gir den).
3. Generell løsning: $a_n^{(h)} + a_n^{(p)}$.
4. Startverdier → konstanter (settes inn i **hele** summen, ikke bare den homogene).

> [!example] Eksamen 2021: $a_n - 5a_{n-1} + 6a_{n-2} = 2n - 7$
> - Verifiser $a_n^{(p)} = n$: $n - 5(n-1) + 6(n-2) = 2n - 7$ ✔
> - Homogen: $r^2 - 5r + 6 = 0$ → $A\,2^n + B\,3^n$
> - Alle løsninger: $a_n = A\,2^n + B\,3^n + n$

## Se også
[[First-order recurrence]] · [[Linear homogeneous recurrence]]
