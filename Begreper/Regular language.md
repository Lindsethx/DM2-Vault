---
aliases: [regulært språk, regulære språk]
tags: [begrep, tema/04]
---
# Regular language (regulært språk)

> [!abstract] Kort sagt
> Et språk er regulært hvis det kan beskrives av **én** av disse – og da kan det beskrives av alle:

```mermaid
graph LR
  R[Regex] -->|Thompson| N[NFA]
  N -->|subset construction| D[DFA]
  D -->|state elimination| R
  N <-->|direkte| G[Høyreregulær grammatikk]
```

- [[Regular expression]]
- [[NFA]] / [[DFA]]
- [[Right-regular grammar|Høyreregulær grammatikk]] (type 3)

## Ikke regulært
$a^n b^n$, balanserte parenteser, palindromer – en endelig automat kan ikke telle ubegrenset.

## Se også
[[Chomsky hierarchy]] · [[04 Automater og regex]]
