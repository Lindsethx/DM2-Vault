---
aliases: [språk, formelt språk, formal language, L(G), which language, hvilket språk]
tags: [begrep, tema/03, tema/04]
---
# Language (formelt språk)

> [!abstract] Kort sagt
> Et språk er en **mengde strenger** over et [[Alphabet|alfabet]]. $L(G)$ er språket en grammatikk genererer; $L(r)$ er språket en regex beskriver.

## Operasjoner på språk
- Union: $L_1 \cup L_2$
- [[Concatenation|Konkatenering]]: $L_1 L_2 = \{xy : x\in L_1, y \in L_2\}$
- [[Kleene star]]: $L^* = \{\varepsilon\} \cup L \cup LL \cup \dots$

## «Hvilket språk genererer grammatikken?»
Beskriv hver ikke-terminal for seg, og kombiner.

> [!example] Øving 3
> ```
> s → A B C
> A → a A | ε        → a^n
> B → b B | b        → b^m, m ≥ 1
> C → b C c | ε      → b^k c^k
> ```
> Språket: $a^n\, b^{m}\, b^k c^k$ med $m \ge 1$, altså $\{a^n b^j c^k : n \ge 0,\ j \ge k+1\}$.

## Spesialtilfeller
- $\emptyset$ – ingen strenger (f.eks. hvis startsymbolet aldri kan bli ferdig).
- $\{\varepsilon\}$ – bare den tomme strengen.

## Se også
[[Oppskrift – Hvilket språk genererer grammatikken]] · [[Regular language]]
