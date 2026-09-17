---
tags: [cheatsheet, tema/06]
---
# 6 · Cheatsheet – Relasjoner

## Definisjoner ($R\subseteq A\times A$)

| | Definisjon | Matrise |
|---|---|---|
| Refleksiv | $\forall a: aRa$ | diagonal = 1 |
| Symmetrisk | $aRb\Rightarrow bRa$ | $M^T = M$ |
| Antisymmetrisk | $aRb\land bRa\Rightarrow a = b$ | $M\land M^T\le I$ |
| Transitiv | $aRb\land bRc\Rightarrow aRc$ | $M\odot M\le M$ |

## Typer

| | R | S | A | T | + |
|---|---|---|---|---|---|
| Ekvivalens | ✔ | ✔ | | ✔ | |
| Partiell ordning | ✔ | | ✔ | ✔ | |
| Total ordning | ✔ | | ✔ | ✔ | alle sammenlignbare |

## Standardeksempler

| Relasjon | R | S | A | T | Type |
|---|---|---|---|---|---|
| $=$ | ✔ | ✔ | ✔ | ✔ | ekv. + partiell |
| $\le$ | ✔ | ✘ | ✔ | ✔ | total |
| $<$ | ✘ | ✘ | ✔ | ✔ | – |
| $\subseteq$ | ✔ | ✘ | ✔ | ✔ | partiell |
| $\mid$ på $\mathbb N$ | ✔ | ✘ | ✔ | ✔ | partiell |
| $\equiv\pmod n$ | ✔ | ✔ | ✘ | ✔ | ekvivalens |
| $A\times A$ | ✔ | ✔ | ✘ | ✔ | ekvivalens (1 klasse) |

## Bevismaler
- **Ja:** «La $a$ være vilkårlig…» / «Anta $aRb$, altså …»
- **Nei:** ett konkret moteksempel med tall
- Antisymmetri med $\mid$: ta $b = 0$ separat
- «Har samme $f$» → arver R, S, T fra $=$

## Ekvivalensklasser
$[a] = \{x: xRa\}$ · like eller disjunkte · dekker $A$ · = partisjon

## Minste vs minimalt
Minste: under **alle** · Minimalt: **ingen** under · Total ordning ⇒ samme ting

## Union
Bevarer: refleksiv, symmetrisk · Bevarer ikke: transitiv, antisymmetrisk
