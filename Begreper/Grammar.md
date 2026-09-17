---
aliases: [grammatikk, grammatikker, grammar as tuple, 4-tuppel, firetuppel, formell grammatikk]
tags: [begrep, tema/03]
---
# Grammar (grammatikk)

> [!abstract] Kort sagt
> Et regelsett som beskriver hvilke strenger som hører til et [[Language|språk]]. Formelt en **4-tuppel** $(T, NT, s, R)$.

## Definisjon
- $T$ – [[Terminal and nonterminal|terminaler]] (symbolene som står i ferdige strenger)
- $NT$ – [[Terminal and nonterminal|ikke-terminaler]] (hjelpesymboler), disjunkt med $T$
- $s \in NT$ – startsymbolet
- $R$ – [[Production rule|regler]], par $(l, r)$ med $l, r \in (T \cup NT)^*$

> [!example] $a^n b^n$
> $$G = (\{a, b\},\ \{S\},\ S,\ \{(S, aSb),\ (S, \varepsilon)\})$$
> Avledning av «aabb»: $S \to aSb \to aaSbb \to aabb$.

## Konvensjoner i kurset (EBNF-form)
- Ikke-terminaler = alle symboler på venstresiden.
- Første regel sitt venstresymbol = startsymbol.
- Resten er terminaler (ofte i 'apostrofer').

## Se også
[[EBNF]] · [[Derivation]] · [[Chomsky hierarchy]] · [[Oppskrift – EBNF til 4-tuppel]]
