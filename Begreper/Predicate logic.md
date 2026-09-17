---
aliases: [predikatlogikk, førsteordens logikk, predikat, term, predicate]
tags: [begrep, tema/01]
---
# Predicate logic (predikatlogikk)

> [!abstract] Kort sagt
> Utsagnslogikk + **variabler over objekter**, **funksjoner**, **predikater** og **[[Quantifiers|kvantorer]]** ($\forall$, $\exists$).

## Syntaks fra kurset
**Termer** (ting):
- En variabel er en term.
- $f(t_1,\dots,t_n)$ er en term hvis alle $t_i$ er termer. Konstanter er funksjoner med 0 argumenter.

**Formler** (sant/usant):
- $P(t_1,\dots,t_n)$ – et predikat anvendt på termer.
- $t_1 = t_2$.
- $\neg F$, $A\land B$, $A \lor B$, $A \Rightarrow B$.
- $\forall x\, F$ og $\exists x\, F$.

> [!example] Eksempel
> «Alle har en mor»: $\forall x\, \exists y\, \text{Mor}(y, x)$
> Her er $\text{Mor}$ et predikat, $x,y$ variabler.

## Term vs. formel
- $s(0) + x$ er en **term** (en verdi).
- $s(0) + x = x$ er en **formel** (sant eller usant).

## Se også
[[Quantifiers]] · [[Propositional logic]] · [[Peano axioms]]
