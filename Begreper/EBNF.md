---
aliases: [Extended Backus-Naur Form, BNF, EBNF-grammatikk]
tags: [begrep, tema/03]
---
# EBNF (Extended Backus–Naur Form)

> [!abstract] Kort sagt
> En kompakt skrivemåte for [[Grammar|grammatikker]] med ekstra operatorer for valgfritt og repetisjon.

| Notasjon | Betyr | Som vanlige regler (ny ikke-terminal $Y$) |
|---|---|---|
| `A \| B` | A eller B | to regler |
| `[ X ]` | 0 eller 1 X | $Y \to X \mid \varepsilon$ |
| `{ X }` | 0 eller flere X | $Y \to \varepsilon \mid Y X$ |
| `{ X }+` | 1 eller flere X | $Y \to X \mid Y X$ |
| `( … )` | gruppering | ny ikke-terminal for gruppen |

> [!example] Eksamen 2021
> `real → 'digit' { 'digit' } '.' { 'digit' } [ scaling ]`
> blir
> - `(real, 'digit' digit_rep '.' digit_rep scaling_opt)`
> - `(digit_rep, )`, `(digit_rep, digit_rep 'digit')`
> - `(scaling_opt, )`, `(scaling_opt, scaling)`

> [!tip] Gjenbruk
> Samme `{ 'digit' }` to steder kan dele én ny ikke-terminal.

## Se også
[[Oppskrift – EBNF til 4-tuppel]] · [[Grammar]] · [[Regular expression]] (lignende operatorer)
