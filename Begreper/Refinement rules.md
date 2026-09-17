---
aliases: [refinementregler, refinement-regler, InV, InC, InA, Las, introduce local variable, introduce constant, introduce assertion, introduce loop]
tags: [begrep, tema/05]
---
# Refinement rules (refinementregler)

> [!abstract] Kort sagt
> Navngitte regler du bruker for å gå fra spesifikasjon til kode. Eksamen gir lista – du må velge riktige og sjekke bevisforpliktelsen.

| Kort | Navn | Regel | Bevisforpliktelse |
|---|---|---|---|
| **Str** | [[Strengthen postcondition]] | `{pre} v:=v'\|rel1  [=  {pre} v:=v'\|rel2` | $pre \land rel_2 \Rightarrow rel_1$ |
| **Wep** | [[Weaken precondition]] | `{pre1}  [=  {pre2}` | $pre_1 \Rightarrow pre_2$ |
| **Fra** | [[Contract frame]] | `x,v:=x',v'\|rel ∧ x'=x  [=  v:=v'\|rel[x'\x]` | – |
| **Ass** | [[Introduce assignment]] | `x:=x'\|x'=E  [=  x:=E` | – |
| **Rew** | [[Rewrite]] | `{E1=E2} v:=v'\|rel[E1]  [=  v:=v'\|rel[E2]` | – |
| **InI** | [[Introduce IF]] | `{pre} S  [=  if G then {G∧pre} S else {¬G∧pre} S` | – |
| **Las** | Insert leading assignment | `v,x:=v',x'\|rel  [=  x:=E; v,x:=v',x'\|rel` | $rel$ nevner ikke $x$ |
| **InV** | Introduce local variable | `{pre} v:=v'\|rel  [=  VAR l:T. l:=E; {pre} v,l:=v',l'\|rel` | – |
| **InC** | Introduce constant | `… [= CONST c:T. c:=E; {pre} v:=v'\|rel` | – |
| **InA** | Introduce assertion | `v:=E  [=  v:=E; {v=E}` | $E$ nevner ikke $v$ |

## Huskeregel
- **Wep og Str** = «koden er mer tolerant og mer presis enn krevd».
- **Fra** = «koden rører færre variabler».
- **Ass** = «siste steg: gjør relasjonen om til en faktisk tilordning».

## Se også
[[Refinement]] · [[Oppskrift – Er koden korrekt (refinement)]]
