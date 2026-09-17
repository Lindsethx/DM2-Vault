---
aliases: [Chomsky-hierarkiet, grammatikktyper, type 0, type 1, type 2, type 3, grammar types]
tags: [begrep, tema/03]
---
# Chomsky hierarchy (Chomsky-hierarkiet)

> [!abstract] Kort sagt
> Fire nivåer av grammatikker – jo lavere type, jo mer uttrykkskraft.

| Type | Navn | Regelform | Maskin | Eksempelspråk |
|---|---|---|---|---|
| 3 | [[Right-regular grammar\|Regulær]] | $A \to tB \mid t \mid B \mid \varepsilon$ | [[Finite automaton\|DFA/NFA]] | $a^n b^m$ |
| 2 | [[Context-free grammar\|Kontekstfri]] | $A \to \gamma$ | Stakkautomat | $a^n b^n$, $a^n b^m c^n$ |
| 1 | Kontekstsensitiv | $\alpha A\beta \to \alpha\gamma\beta$ | Lineært begrenset automat | $a^n b^n c^n$ |
| 0 | Ubegrenset | alt | [[Turing machine\|Turingmaskin]] | alt beregnbart |

Hver type inneholder de lavere: regulær ⊂ kontekstfri ⊂ kontekstsensitiv ⊂ ubegrenset.

## Intuisjon: hvor mye må du «huske»?
- **Type 3:** bare en endelig tilstand. Kan ikke telle ubegrenset → kan ikke sjekke $a^n b^n$.
- **Type 2:** en stakk. Kan matche *ett* par (a-er mot b-er, eller parenteser).
- **Type 1:** kan matche flere ting samtidig, som $a^n b^n c^n$.

## Se også
[[Grammar]] · [[Regular language]]
