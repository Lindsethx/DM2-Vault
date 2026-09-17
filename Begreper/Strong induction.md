---
aliases: [sterk induksjon, fullstendig induksjon, complete induction]
tags: [begrep, tema/02]
---
# Strong induction (sterk induksjon)

> [!abstract] Kort sagt
> Som vanlig induksjon, men i steget antar du $S(i)$ for **alle** $n_0 \le i \le k$, ikke bare $S(k)$.

## Når trenger du det?
Når $S(k+1)$ avhenger av **flere** tidligere verdier – typisk følger som $s_{n+2} = s_{n+1} + s_n$ eller $s_{n+2} = s_n + 2$.

> [!warning] Flere startsteg!
> Går rekursjonen **to** steg tilbake, må du sjekke **to** startverdier (f.eks. $n=0$ og $n=1$). Eksamen 2022 oppg. 2 trekker for dette.

> [!example] Eksamen 2022 (skissert)
> $s_0 = 1,\ s_1 = 2,\ s_{n+2} = s_n + 2$. Vis $s_i < s_{i+1}$.
> - Base: $s_0 = 1 < 2 = s_1$ og $s_1 = 2 < 3 = s_2$.
> - Steg: $s_{m+2} < s_{m+3} \iff s_m + 2 < s_{m+1} + 2 \iff s_m < s_{m+1}$ – sant ved antagelsen.

## Se også
[[Mathematical induction]] · [[Recurrence relation]]
