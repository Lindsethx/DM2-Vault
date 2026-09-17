---
aliases: [første ordens rekurrens, førsteordens, first order, iterasjon, teleskopering, unrolling]
tags: [begrep, tema/07]
---
# First-order recurrence (første orden)

> [!abstract] Kort sagt
> $a_n = B\,a_{n-1} + f(n)$. Kan løses ved å **rulle ut** (iterere) eller med formelen
> $$a_n = B^n a_0 + \sum_{i=0}^{n-1} B^i f(n-i)$$

> [!example] $a_n = 3a_{n-1} + 2$, $a_0 = 1$
> Homogen: $c\cdot 3^n$. Partikulær konstant $D$: $D = 3D + 2 \Rightarrow D = -1$.
> $a_n = c\,3^n - 1$, $a_0 = 1 \Rightarrow c = 2$ → $a_n = 2\cdot 3^n - 1$

> [!example] Øving 7, oppg. 1: $a_1 = 1$, $a_{n+1} = 2a_n + 1$
> Binært: $1, 11, 111, \dots$ (skift til venstre + 1). Så $a_n = 2^n - 1$.

> [!example] Øving 7, oppg. 2: $a_n = \frac{n}{n+1}a_{n-1} + 1$, $a_0 = 1$
> Gang med $(n+1)$: $(n+1)a_n = n\,a_{n-1} + (n+1)$. La $b_n = (n+1)a_n$: $b_n = b_{n-1} + (n+1)$, $b_0 = 1$.
> Så $b_n = 1 + 2 + \dots + (n+1) = \frac{(n+1)(n+2)}{2}$, og $a_n = \frac{n+2}{2}$.

## Se også
[[Recurrence relation]] · [[Non-homogeneous recurrence]]
