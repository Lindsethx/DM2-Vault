---
aliases: [rekursiv definisjon, rekursjon, recursion, rekursivt definert, recursive function, rekursiv funksjon]
tags: [begrep, tema/02]
---
# Recursive definition (rekursiv definisjon)

> [!abstract] Kort sagt
> Definer noe ved hjelp av **seg selv** på mindre input: en **base** + en **rekursiv regel**.

## Mal
1. **Base:** $f(0) = \dots$ (evt. flere: $f(1)$).
2. **Rekursjon:** $f(n+1) = \text{uttrykk med } f(n), f(n-1), \dots$

> [!example] Eksamen 2021: definer $s_i = (2i + 1) \bmod 4$ rekursivt
> Følgen er $1, 3, 1, 3, \dots$
> $$s_0 = 1, \qquad s_{n+1} = 4 - s_n$$
> Sjekk: $s_1 = 3$, $s_2 = 1$ ✔

> [!example] Aritmetisk følge $s_i = 3i + 2$
> $s_0 = 2,\quad s_{n+1} = s_n + 3$

## Hvor det dukker opp i kurset
- [[Peano arithmetic]] ($+$, $\cdot$ og potens)
- [[String|Strenger]] og funksjoner på strenger (lengde, projeksjon, dobling)
- [[Grammar|Grammatikker]] og [[Regular expression|regex]]
- [[JML]]-spesifikasjoner (`mod2`, `geq`)
- [[Recurrence relation|Rekurrensrelasjoner]]

> [!casio] RECUR-modus
> Regn ut mange ledd raskt: MENU → RECUR, velg type $a_{n+2}$, skriv formelen, sett $a_0, a_1$, trykk TABL. Se [[00 Casio-guide#RECUR – rekursive følger|Casio-guide]].

## Se også
[[Structural induction]] · [[Recurrence relation]]
