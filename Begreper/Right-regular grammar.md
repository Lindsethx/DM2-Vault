---
aliases: [høyreregulær grammatikk, regulær grammatikk, type 3, regular grammar, right-linear grammar]
tags: [begrep, tema/03, tema/04]
---
# Right-regular grammar (høyreregulær grammatikk)

> [!abstract] Kort sagt
> Alle regler har formen $A \to \varepsilon$, $A \to t$, $A \to tB$ eller $A \to B$ (maks **én** terminal, og ikke-terminalen står **til høyre**). Nøyaktig like sterk som [[Finite automaton|endelige automater]].

## Oversettelse til/fra [[NFA]]

| Grammatikk | NFA |
|---|---|
| ikke-terminal $A$ | tilstand $A$ |
| $A \to tB$ | overgang $A \xrightarrow{t} B$ |
| $A \to B$ | overgang $A \xrightarrow{\varepsilon} B$ |
| $A \to \varepsilon$ | $A$ er slutt-tilstand |
| $A \to t$ | $A \xrightarrow{t}$ ny slutt-tilstand |

> [!example] $a^n b^m$ som type 3
> ```
> S → 'a' S | B
> B → 'b' B | ε
> ```

## Se også
[[Oppskrift – Grammatikk og NFA]] · [[Regular language]] · [[Chomsky hierarchy]]
