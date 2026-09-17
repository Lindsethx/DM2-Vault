---
aliases: [generator, generere, genererer, primitive root, primitiv rot]
tags: [begrep, tema/08]
---
# Generator

> [!abstract] Kort sagt
> $g$ er en generator for $G$ hvis potensene (eller multiplene) av $g$ gir **hele** $G$. Ekvivalent: $|g| = |G|$.

## Vise at $g$ er generator
List $g, g^2, g^3, \dots$ til du får $e$. Har du sett alle $|G|$ elementene, er $g$ generator.

> [!example] $\mathbb{Z}/6$
> Generatorer: $k$ med $\gcd(k,6) = 1$ → $1$ og $5$.
> $5$: $5, 4, 3, 2, 1, 0$ ✔

> [!example] Eksamen 2025, tabell (3)
> $y^2 = w$, $y^3 = wy = z$, $y^4 = zy = x = e$. Orden 4 = $|G|$ → $y$ er generator, tabellen er syklisk.

## Se også
[[Cyclic group]]
