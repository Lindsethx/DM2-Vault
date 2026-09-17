---
aliases: [Peano-aksiomene, Peano, peanoaksiomer, Peano numbers, peanotall]
tags: [begrep, tema/01]
---
# Peano axioms (Peano-aksiomene)

> [!abstract] Kort sagt
> Fem aksiomer som bygger opp de naturlige tallene fra **bare** $0$ og en [[Successor function|etterfølgerfunksjon]] $s$.

## Aksiomene (som på eksamen)

| Navn | Aksiom | Betydning |
|---|---|---|
| Ax.1 | $0 \in \mathbb{N}$ | 0 er et tall |
| Ax.2 | $n \in \mathbb{N} \Rightarrow s(n) \in \mathbb{N}$ | etterfølgeren til et tall er et tall |
| Ax.3 | $s(a) = s(b) \Rightarrow a = b$ | ulike tall har ulike etterfølgere |
| Ax.4 | $\neg\exists n: s(n) = 0$ | 0 er ingens etterfølger |
| Ax.5 | $0 \in S \land (\forall n: n\in S \Rightarrow s(n)\in S) \Rightarrow \mathbb{N} \subseteq S$ | **induksjonsaksiomet** |

## Tallene
$1 = s(0)$, $2 = s(1) = s(s(0))$, $3 = s(s(s(0)))$, …

## Intuisjon
Tenk på dominobrikker: 0 er den første (Ax.1), hver brikke har en neste (Ax.2), ingen går i ring (Ax.3, Ax.4), og hvis den første faller og hver brikke velter den neste, faller alle (Ax.5).

Ax.5 er grunnen til at [[Mathematical induction|induksjon]] fungerer.

## Se også
[[Peano arithmetic]] · [[Oppskrift – Peano-bevis]] · [[JML]] (Peano som interface)
