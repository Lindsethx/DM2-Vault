---
aliases: [Str, styrk etterkrav, strengthen relation, strengthen postcondition]
tags: [begrep, tema/05]
---
# Strengthen postcondition (Str)

> [!abstract] Kort sagt
> Du kan erstatte en relasjon med en **strengere** (mer presis) relasjon.
> $$\{pre\}\ v := v' \mid rel_1 \;\sqsubseteq\; \{pre\}\ v := v' \mid rel_2$$
> **Bevisforpliktelse:** $pre \land rel_2 \Rightarrow rel_1$

## Intuisjon
Spesifikasjonen sier «gi meg et partall mellom 0 og 10». Du gir alltid 4. Det er lov – 4 oppfyller kravet.

> [!example] Eksamen 2022
> $\{x=0\}\ x := x' \mid x'^3 - 3x'^2 + 3x' - 9 = 0$
> $\sqsubseteq \{x=0\}\ x := x' \mid x' = x+3$ (Str)
> Bevis: $x=0 \land x'=x+3 \Rightarrow x'=3 \Rightarrow 27 - 27 + 9 - 9 = 0$ ✔
> $\sqsubseteq \{x=0\}\ x := x+3$ ([[Introduce assignment|Ass]])

> [!example] Legg til en betingelse (øving 5)
> $\{x>0 \land y>0\}\ x,y := x',y' \mid y' = x+y$
> $\sqsubseteq \{x>0\land y>0\}\ x,y := x',y' \mid y'=x+y \land y'>0$
> Bevisforpliktelse: $pre \land (y'=x+y \land y'>0) \Rightarrow y'=x+y$ – triviell (conjunctive simplification).

## Se også
[[Refinement rules]] · [[Weaken precondition]]
