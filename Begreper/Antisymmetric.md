---
aliases: [antisymmetrisk, antisymmetri, anti-symmetric, anti-symmetrisk]
tags: [begrep, tema/06]
---
# Antisymmetric (antisymmetrisk)

> [!abstract] Kort sagt
> To **forskjellige** elementer er aldri relatert **begge veier**.
> $$(a,b)\in R \land (b,a)\in R \Rightarrow a = b$$

Ekvivalent ([[Contrapositive|kontraposisjon]], eksamen 2023): $a \neq b \land (a,b)\in R \Rightarrow (b,a)\notin R$.

## Slik sjekker du
- **Liste:** for hvert par $(a,b)$ med $a\ne b$: er $(b,a)$ **ikke** med?
- **Matrise:** $M_R \land M_R^T \le I$ – ingen 1-ere utenfor diagonalen som speiles.
- **Motbevis:** finn $a\ne b$ med $aRb$ og $bRa$.

> [!warning] Antisymmetrisk ≠ ikke symmetrisk
> - $=$ er **både** symmetrisk og antisymmetrisk.
> - $\{(1,2),(2,1),(1,3)\}$ er **verken** symmetrisk eller antisymmetrisk.

> [!example] Eksempler
> - $\le$: $a\le b\land b\le a\Rightarrow a=b$ ✔
> - $2\mid(a+b)$: $1R3$ og $3R1$ men $1\ne3$ ✘
> - $a\mid b$ på $\mathbb{N}$: ✔ – men ta $b = 0$ som eget tilfelle

## Se også
[[Partial order]] · [[Symmetric]]
