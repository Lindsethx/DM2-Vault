---
tags: [kapittel, tema/02]
aliases: [Kapittel 2, Induction Recursion]
---
# 2 · Induksjon og rekursjon

> [!info] Uke 35 · Grimaldi kap. 4 · Quiz 1 · Eksamen oppg. 2
> [[02 Øvingsoppgaver|Øvingsoppgaver]] · [[02 Eksamensoppgaver|Eksamensoppgaver]] · [[02 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
To sider av samme mynt:
- **[[Recursive definition|Rekursjon]]** er hvordan vi *definerer* uendelige ting med endelig tekst: en base + en regel som bygger videre.
- **[[Mathematical induction|Induksjon]]** er hvordan vi *beviser* ting om dem: vis basen, vis at regelen bevarer egenskapen.

Hvis du forstår at en induksjonsbevis **følger strukturen** til den rekursive definisjonen, er hele kapittelet enkelt.

### Induksjon i tre smaker
1. **Vanlig** – over $n$: base $n_0$, steg $k\to k+1$.
2. **[[Strong induction|Sterk]]** – anta alle tidligere tilfeller. Ser rekursjonen to steg tilbake, trenger du **to** startsteg.
3. **[[Structural induction|Strukturell]]** – over [[String|strenger]] ($\varepsilon$, $s\circ a$), regex, trær.

Grunnen til at induksjon virker er Ax.5 i [[Peano axioms]] – ekvivalent med [[Well-ordering principle|velordningsprinsippet]].

### Tallteori
Kapittelet dekker også grunnleggende tallteori, som kommer tilbake i kap. 9:
- [[Number base|Tallbaser]] – gjentatt divisjon
- [[Divisibility|Delelighet]], [[Division algorithm|divisjon med rest]], [[Prime number|primtall]], [[Prime factorization|primtallsfaktorisering]]
- [[GCD]], [[LCM]], [[Euclidean algorithm|Euklids algoritme]], [[Extended Euclidean algorithm|utvidet Euklid]], [[Bézout's identity|Bézout]]

## Metoder
- [[Oppskrift – Induksjonsbevis]]
- [[Oppskrift – Peano-bevis]] (del B)
- [[Oppskrift – Tallbaser]]
- [[Oppskrift – GCD, LCM og Bézout]]
- [[Oppskrift – Divisjon med rest]]

## På eksamen
Oppgave 2 er et **induksjonsbevis**: over Peano-tall (2023, 2024), over strenger (2025), over en rekursiv følge (2022), eller over reelle potenser (2021). Noen ganger «definer rekursivt» (2021).

> [!casio] Kalkulator i dette kapittelet
> - Regn ut rekursive følger: RECUR → [[00 Casio-guide#RECUR – rekursive følger]]
> - GCD/LCM/rest/baser → [[00 Casio-guide#GCD, LCM og rest]] · [[00 Casio-guide#Tallbaser]]
