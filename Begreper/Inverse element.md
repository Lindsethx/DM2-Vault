---
aliases: [inverst element, invers, inverse, gruppeinvers, a^-1, group inverse]
tags: [begrep, tema/08]
---
# Inverse element ($a^{-1}$)

> [!abstract] Kort sagt
> $a^{-1}$ er elementet som «angrer» $a$: $a\cdot a^{-1} = a^{-1}\cdot a = e$.

## Finne i Cayley-tabell
I raden for $a$: finn kolonnen der $e$ står. Den kolonnens overskrift er $a^{-1}$.

## Regneregler
- $(a^{-1})^{-1} = a$
- $(ab)^{-1} = b^{-1}a^{-1}$

> [!example] Eksamen 2024
> **(a)** Vis $(ab)^{-1} = b^{-1}a^{-1}$: $(b^{-1}a^{-1})(ab) = b^{-1}(a^{-1}a)b = b^{-1}eb = b^{-1}b = e$ ✔
> **(b)** $a\cdot(b^{-1}a)^{-1} = a\cdot a^{-1}(b^{-1})^{-1} = e\cdot b = b$

## I konkrete grupper
- $(\mathbb{Z}/n, +)$: $a^{-1} = n - a$
- $(P_n,\cdot)$: [[Modular inverse]], finnes med [[Extended Euclidean algorithm|utvidet Euklid]]

## Se også
[[Group]] · [[Modular inverse]]
