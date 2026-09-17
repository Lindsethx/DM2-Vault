---
aliases: [syklisk gruppe, sykliske grupper, cyclic, syklisk undergruppe, "⟨g⟩"]
tags: [begrep, tema/08]
---
# Cyclic group (syklisk gruppe)

> [!abstract] Kort sagt
> En gruppe som genereres av **ett** element: $G = \langle g\rangle = \{g^k : k\in\mathbb{Z}\}$. Da kalles $g$ en [[Generator|generator]].

## Kriterium for endelig $G$
$G$ er syklisk ⟺ det finnes et element med orden $= |G|$.

## Fakta
- Alle sykliske grupper er [[Abelian group|abelske]].
- Alle undergrupper av en syklisk gruppe er sykliske.
- $\mathbb{Z}/n$ er syklisk; $k$ er generator ⟺ $\gcd(k,n) = 1$.
- $\mathbb{Z}/m\times\mathbb{Z}/n$ er syklisk ⟺ $\gcd(m,n) = 1$.
- Grupper av **primtallsorden** er sykliske.

> [!example] Eksempler
> - $P_5 = \{1,2,3,4\}$: $2^1=2,\ 2^2=4,\ 2^3=3,\ 2^4=1$ → syklisk med generator 2 (eksamen 2022)
> - $\mathbb{Z}/2\times\mathbb{Z}/3$: $(1,1)$ har orden $\operatorname{lcm}(2,3) = 6$ → syklisk (eksamen 2021)
> - $P_8$: alle har orden ≤ 2 < 4 → ikke syklisk
> - $\mathbb{Z}/3\times\mathbb{Z}/3$: alle har orden ≤ 3 < 9 → ikke syklisk

## Se også
[[Generator]] · [[Order of an element]]
