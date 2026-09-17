---
aliases: [kvantorer, kvantor, "∀", "∃", for alle, det finnes, allkvantor, eksistenskvantor]
tags: [begrep, tema/01]
---
# Quantifiers (kvantorer)

> [!abstract] Kort sagt
> - $\forall x\, P(x)$: $P$ gjelder for **alle** $x$.
> - $\exists x\, P(x)$: $P$ gjelder for **minst én** $x$.

## Rekkefølgen betyr noe!
$$\exists x\, \forall y\, F \;\Rightarrow\; \forall y\, \exists x\, F \qquad \text{(alltid sann)}$$
$$\forall y\, \exists x\, F \;\Rightarrow\; \exists x\, \forall y\, F \qquad \text{(ikke alltid sann)}$$

> [!example] Intuisjon
> La $F$ = «$x$ er sjefen til $y$».
> - $\exists x \forall y$: Det finnes **én** person som er sjef for alle.
> - $\forall y \exists x$: Alle har **en** sjef (kan være forskjellige).
>
> Finnes én felles sjef, har selvsagt alle en sjef ✔. Men at alle har en sjef betyr ikke at det er samme person ✘.

> [!example] Over naturlige tall
> - $\forall x\, \exists y\, (y > x)$ – sant (ta $y = x+1$).
> - $\exists y\, \forall x\, (y > x)$ – usant (ingen største tall).

## Negasjon
$\neg\forall x\, P \equiv \exists x\, \neg P$. For å motbevise «alle» holder ett [[Counterexample|moteksempel]].

## Se også
[[Predicate logic]] · [[De Morgan's laws]] · [[Counterexample]]
