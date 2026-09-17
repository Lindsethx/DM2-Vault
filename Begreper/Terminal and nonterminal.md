---
aliases: [terminal, terminaler, ikke-terminal, ikke-terminaler, nonterminal, nonterminals, metasymbol, token, start symbol, startsymbol]
tags: [begrep, tema/03]
---
# Terminal and nonterminal

> [!abstract] Kort sagt
> - **Terminal:** et «ekte» tegn som havner i den ferdige strengen (`a`, `'if'`, `'('`, `'digit'`). Kan ikke erstattes.
> - **Ikke-terminal:** en plassholder som *må* erstattes via en regel (`S`, `Expr`, `Block`).

## Tommelfingerregel
- Står på venstresiden av en regel → ikke-terminal.
- Står bare på høyresiden → terminal.
- Quiz-snarvei: stor forbokstav = ikke-terminal, liten = terminal (hvis oppgaven bruker den stilen).

> [!warning] $\varepsilon$ er verken eller
> Den [[Empty string|tomme strengen]] er ikke et symbol. I en 4-tuppel skriver du regelen som `(X, )` eller `[X, []]`, og $\varepsilon$ skal **ikke** i $T$ eller $NT$.

## En ikke-terminal som aldri forsvinner
Har en ikke-terminal bare regler som gjenskaper seg selv (f.eks. `A → Aa` som eneste regel), kan den **aldri** bli til bare terminaler. Grener som går gjennom den gir ingen strenger – kanskje blir hele språket tomt.

## Se også
[[Grammar]] · [[Production rule]]
