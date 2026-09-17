---
tags: [cheatsheet, tema/05]
---
# 5 · Cheatsheet – Korrekte programmer

## Korrekthet
- Korrekt = oppfyller spesifikasjonen for **alle** tillatte input
- Testing: finner feil, beviser ikke fravær
- Metoder: correct construction · testing · simulation · formal proofs · model checking

## LTL

| | |
|---|---|
| $G f$ | alltid |
| $F f$ | til slutt |
| $X f$ | neste |
| $f\,U\,r$ | $f$ til $r$ (og $r$ skjer) |
| $f\,R\,r$ | $r$ til og med $f$ (trenger ikke skje) |

- $G(p\Rightarrow F q)$ = hver $p$ følges av $q$ · $GF$ = uendelig ofte · $FG$ = til slutt alltid

## Hoare / spesifikasjon
- $\{P\}\ A\ \{Q\}$
- $\{pre\}\ v := v'\mid rel$ – $v$ = ramme, $v'$ = nye verdier
- pre = klientens ansvar · post = leverandørens ansvar
- Utenfor rammen: $x' = x$ implisitt
- Spesifikasjon = **parallell**

## Refinement $S\sqsubseteq K$ – «K implementerer S»

| Regel | Endring | Bevis |
|---|---|---|
| Wep | $\{pre_1\}\sqsubseteq\{pre_2\}$ | $pre_1\Rightarrow pre_2$ |
| Str | $rel_1\sqsubseteq rel_2$ | $pre\land rel_2\Rightarrow rel_1$ |
| Fra | fjern $x$ fra ramme når $x' = x$ | – |
| Ass | `x:=x'\|x'=E` ⊑ `x:=E` | – |
| Rew | $\{E_1 = E_2\}$: bytt $E_1$ med $E_2$ | – |
| InI | if G then {G∧pre} S else {¬G∧pre} S | – |
| Las | legg til `x:=E;` foran | $rel$ nevner ikke $x$ |
| InV / InC | lokal variabel / konstant | – |

## Er koden korrekt?
1. $pre_S\Rightarrow pre_K$? (Wep)
2. $pre\land rel_K\Rightarrow rel_S$? (Str) – test $x = 0, 1, 2$
3. Mindre ramme? (Str + Fra)
4. Sekvensiell vs parallell?
- Ja → navngi regler · Nei → moteksempel

## JML
```java
//@ requires p != null;
//@ ensures \result == (p==zero()) ? A
//@                  : (p==one())  ? B
//@                  : f(pred(pred(p)))
```
`zero()` · `succ(p)` · `pred(p)` · `add(a,b)` · `one()`
