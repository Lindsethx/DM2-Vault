---
aliases: [refinement, forfining, raffinering, "[=", refinement calculus, refinementkalkyle]
tags: [begrep, tema/05]
---
# Refinement ($\sqsubseteq$, skrevet `[=`)

> [!abstract] Kort sagt
> $P_1 \sqsubseteq P_2$ betyr: **$P_2$ er en korrekt implementasjon av $P_1$**. Alt $P_1$ lover, holder $P_2$ også.

## Intuisjon
$P_2$ er «minst like god»: den tåler minst like mange input (svakere forkrav) og lover minst like mye (sterkere etterkrav).

## Kjeden fra spesifikasjon til kode
$$\text{spes} \sqsubseteq \text{mellomsteg}_1 \sqsubseteq \dots \sqsubseteq \text{kode}$$
Hvert steg bruker én navngitt [[Refinement rules|regel]] og (ofte) en **bevisforpliktelse** (proof obligation).

## Eksamen: «er koden korrekt?»
- **Ja** → navngi reglene: typisk [[Weaken precondition|Wep]] + [[Strengthen postcondition|Str]] + [[Contract frame|Fra]], evt. [[Introduce assignment|Ass]].
- **Nei** → gi et konkret [[Counterexample|moteksempel]] (verdi av $x$ der koden bryter spesifikasjonen).

## Se også
[[Oppskrift – Er koden korrekt (refinement)]] · [[Refinement rules]]
