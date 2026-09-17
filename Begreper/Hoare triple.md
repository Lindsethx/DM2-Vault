---
aliases: [Hoare-trippel, Hoare-logikk, Hoare logic, "{P} A {Q}"]
tags: [begrep, tema/05]
---
# Hoare triple $\{P\}\ A\ \{Q\}$

> [!abstract] Kort sagt
> «Hvis $P$ holder før $A$ kjøres, holder $Q$ etterpå.»

- $P$ – [[Precondition|forkrav]]
- $A$ – programmet
- $Q$ – [[Postcondition|etterkrav]]

> [!example] Gyldige og ugyldige
> - $\{x = 3\}\ x := 2x\ \{x = 6\}$ ✔
> - $\{x > 0\}\ x := x - 1\ \{x > 0\}$ ✘ – moteksempel $x = 1$ gir $x = 0$
> - $\{x > 1\}\ x := x - 1\ \{x > 0\}$ ✔

## Kobling til spesifikasjonssetninger
$\{pre\}\ v := v' \mid rel$ er samme idé, men etterkravet er en **relasjon** mellom gammel $v$ og ny $v'$.

## Se også
[[Specification statement]] · [[Program correctness]]
