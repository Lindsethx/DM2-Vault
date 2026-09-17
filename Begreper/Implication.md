---
aliases: [implikasjon, "⇒", "→", hvis-så, if-then, materiell implikasjon]
tags: [begrep, tema/01]
---
# Implication ($p \Rightarrow q$)

> [!abstract] Kort sagt
> «Hvis $p$, så $q$». Usann **bare** når $p$ er sann og $q$ er usann.

| $p$ | $q$ | $p \Rightarrow q$ |
|---|---|---|
| F | F | **T** |
| F | T | **T** |
| T | F | F |
| T | T | T |

## Intuisjon: et løfte
«Hvis det regner, tar jeg paraply.» Løftet er bare brutt hvis det regner og du *ikke* tar paraply. Regner det ikke, har du ikke brutt noe – uansett hva du gjør.

Derfor er for eksempel $1=2 \Rightarrow 3=4$ **sant** (usann premiss).

## Den viktigste omskrivingen
$$p \Rightarrow q \;\equiv\; \neg p \lor q$$
Denne brukes nesten i hvert inferensbevis. I eksamensarket kalles den (litt misvisende) «contraposition».

## Relaterte former

| Form | Uttrykk | Ekvivalent med $p\Rightarrow q$? |
|---|---|---|
| [[Contrapositive\|Kontraposisjon]] | $\neg q \Rightarrow \neg p$ | ✔ ja |
| Omvendt (converse) | $q \Rightarrow p$ | ✘ nei |
| Invers | $\neg p \Rightarrow \neg q$ | ✘ nei |
| Negasjon | $p \land \neg q$ | – (motsatt) |

## Se også
[[Contrapositive]] · [[Biconditional]] · [[Inference rules]]
