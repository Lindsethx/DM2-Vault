---
aliases: [tvetydighet, tvetydig, ambiguous, flertydig, dangling else]
tags: [begrep, tema/03]
---
# Ambiguity (tvetydighet)

> [!abstract] Kort sagt
> En grammatikk er **tvetydig** hvis det finnes **én streng** med **to forskjellige [[Syntax tree|syntakstrær]]**.

## Slik viser du at en grammatikk er tvetydig
1. Finn en kort streng.
2. Tegn to forskjellige trær for den.
3. Konkluder: «to trær for samme streng → tvetydig».

## Typiske kilder

| Mønster | Problem | Eksempel |
|---|---|---|
| `E → E O E` | venstre/høyre-gruppering | `1+2+3` |
| `A → A A` eller `C → C C` | samme | `ccc` |
| `if … then S [else S]` | **dangling else** | `if a then if b then x else y` |
| to veier til samme ting | `A → B`, `A → BB`, `B → C`, `B → CC` | `cc` (eks. 2025) |

> [!example] Dangling else (eksamen 2022 og øving 3)
> `if true then if false then true else false`
> - Tre 1: `else` hører til det **indre** `if`.
> - Tre 2: `else` hører til det **ytre** `if`.
> Samme streng, to trær → tvetydig.

> [!warning] Ikke bland med
> - To derivasjoner med **samme** tre er *ikke* tvetydighet.
> - To trær for **forskjellige** strenger er *ikke* tvetydighet (eksamen 2024 oppg. 3).

## Å fjerne tvetydighet
Innfør presedensnivåer: `E → E '+' T | T`, `T → T '*' F | F`, `F → num | '(' E ')'`.

## Se også
[[Oppskrift – Sjekke tvetydighet]] · [[Operator precedence and associativity]]
