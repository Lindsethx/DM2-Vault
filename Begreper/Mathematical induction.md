---
aliases: [induksjon, induksjonsbevis, matematisk induksjon, induction, induksjonsprinsippet]
tags: [begrep, tema/02]
---
# Mathematical induction (induksjon)

> [!abstract] Kort sagt
> Vil du vise $S(n)$ for alle $n \ge n_0$: vis **startsteget** $S(n_0)$ og **induksjonssteget** $S(k) \Rightarrow S(k+1)$.

## Oppsettet eksamen forventer
1. **Induction start (base):** Bevis $S(n_0)$.
2. **Induction assumption (hypotese):** Anta $S(k)$ for en vilkårlig $k \ge n_0$.
3. **Induction step:** Bevis $S(k+1)$ – og **merk tydelig** hvor du bruker antagelsen.

## Intuisjon: dominobrikker
Startsteget velter første brikke. Induksjonssteget sier at hver brikke velter neste. Da faller alle.

> [!example] $1 + 3 + 5 + \dots + (2n-1) = n^2$
> - **Base** $n=1$: $1 = 1^2$ ✔
> - **Antagelse:** $1 + 3 + \dots + (2k-1) = k^2$
> - **Steg:** $\underbrace{1 + \dots + (2k-1)}_{=k^2 \text{ (antagelse)}} + (2k+1) = k^2 + 2k + 1 = (k+1)^2$ ✔

## Varianter
- [[Strong induction|Sterk induksjon]] – anta *alle* tidligere tilfeller.
- [[Structural induction|Strukturell induksjon]] – over strenger, trær, regex.
- Peano-induksjon: steg fra $k$ til $s(k)$ (se [[Peano axioms]], Ax.5).

> [!casio] Sjekk påstanden først
> Før du beviser en formel, sjekk den for $n=1..10$ i TABLE- eller RECUR-modus. Stemmer den ikke, er det ingen vits å bevise. Se [[00 Casio-guide#RECUR – rekursive følger|Casio-guide]].

## Se også
[[Oppskrift – Induksjonsbevis]] · [[Recursive definition]]
