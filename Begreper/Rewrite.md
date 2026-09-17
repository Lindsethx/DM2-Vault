---
aliases: [Rew, rewrite rule, omskriving, skriv om]
tags: [begrep, tema/05]
---
# Rewrite (Rew)

> [!abstract] Kort sagt
> Hvis forkravet sier $E_1 = E_2$, kan du bytte $E_1$ med $E_2$ i relasjonen (og droppe forkravet).
> $$\{E_1 = E_2\}\ v := v' \mid rel[E_1] \;\sqsubseteq\; v := v' \mid rel[E_2]$$

> [!example] Eksamen 2021
> `{ x=12 } a := a' | a' = a + 2*x`
> [= (Rew) `a := a' | a' = a + 2*12`

## Se også
[[Refinement rules]]
