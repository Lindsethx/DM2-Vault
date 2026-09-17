---
tags: [oppskrift, tema/02]
---
# Oppskrift – Tallbaser

Se [[Number base]].

## Base 10 → base $b$
1. Del tallet på $b$: skriv kvotient og **rest**.
2. Del kvotienten på $b$ igjen. Gjenta til kvotienten er 0.
3. Les restene **nedenfra og opp**.
4. Rester $\ge 10$ skrives som bokstaver: A=10, B=11, …, E=14.

## Base $b$ → base 10
$d_k\cdots d_1d_0 = d_k b^k + \dots + d_1 b + d_0$. Tips: Horner – $((d_k\cdot b + d_{k-1})\cdot b + \dots)$.

## «Hvilken base gjør $x$ til $13$?»
$13_b = 1\cdot b + 3 = x\Rightarrow b = x - 3$. (Krever $b > 3$, ellers er sifferet 3 ulovlig.)

> [!example] $123$ til base 15
> $123 = 8\cdot 15 + 3$, $8 = 0\cdot 15 + 8$ → $83_{15}$

> [!casio] Casio
> - `123 Int÷ 15` → 8, `123 Rmdr 15` → 3.
> - For base 2/8/16: SET UP → Mode → Oct, skriv `d123` (d finnes under F-tastene i BASE-menyen) → `173`.
