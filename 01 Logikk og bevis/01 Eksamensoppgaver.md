---
tags: [eksamen, tema/01]
---
# 1 · Eksamensoppgaver – Logikk og bevis

[[01 Logikk og bevis|← Teori]] · [[01 Øvingsoppgaver|Øvingsoppgaver]] · [[01 Cheatsheet|Cheatsheet]]

> [!info] Oppgave 1 på eksamen hører til dette kapittelet
> Oppgavetekstene er forkortet. Se originalene i eksamens-PDF-ene.

## 2025 – Oppgave 1: sannhetstabell og inferenser
**Teorem:** $[(\neg p\lor\neg q)\Rightarrow(p\land q\land r)]\Leftrightarrow[p\land q]$
(a) Bevis med sannhetstabell. (b) Bevis med logiske inferenser.

**Metode:** [[Oppskrift – Sannhetstabell]] · [[Oppskrift – Bevis med inferensregler]]

> [!tip]- Hint
> Kall $P_1 = \neg p\lor\neg q$, $P_2 = p\land q\land r$, $P_3 = P_1\Rightarrow P_2$. For (b): skriv om $P_3$ med $A\Rightarrow B\equiv\neg A\lor B$ og De Morgan. Vis så begge retninger av $\Leftrightarrow$.

> [!success]- Løsning
> **(a)**
>
> | p | q | r | ¬p | ¬q | P1 | P2 | P3 | p∧q | P3⇔(p∧q) |
> |---|---|---|---|---|---|---|---|---|---|
> | F | F | F | T | T | T | F | F | F | T |
> | T | F | F | F | T | T | F | F | F | T |
> | F | T | F | T | F | T | F | F | F | T |
> | T | T | F | F | F | F | F | T | T | T |
> | F | F | T | T | T | T | F | F | F | T |
> | T | F | T | F | T | T | F | F | F | T |
> | F | T | T | T | F | T | F | F | F | T |
> | T | T | T | F | F | F | T | T | T | T |
>
> Siste kolonne er T overalt.
>
> **(b)** $P_3\equiv(p\land q)\lor(p\land q\land r)$ (contraposition, De Morgan, double negation).
> ⇒: $(p\land q)\lor(p\land q\land r)\Rightarrow(p\land q)\lor(p\land q)\equiv p\land q$ (conj. simpl., idempotence)
> ⇐: $p\land q\Rightarrow(p\land q)\lor(p\land q\land r)$ (disj. ampl.)
> Kombiner med definition of ⇔.

## 2024 – Oppgave 1: finn feilen
**Spørsmål:** For hvilke $n\in\mathbb N$ er $n + n = n\cdot n$? **Svar gitt:** $n = 2$, bevist ved å dele på $n$. Finn feilene og rett dem.

> [!tip]- Hint
> Hva skjer hvis $n = 0$? Hvor mange løsninger har en andregradsligning?

> [!success]- Løsning
> Svaret er ufullstendig: også $n = 0$. Beviset deler på $n$, ulovlig for $n = 0$.
> Riktig: $n = 0\lor n = 2$. Bevis med to tilfeller:
> - $n = 0$: $0\cdot 2 = 0\cdot 0 \Rightarrow 0 = 0$ ✔
> - $n\ne 0$: $n\cdot 2 = n\cdot n\Rightarrow 2 = n$ (del på $n$)

## 2023 – Oppgave 1: Peano direkte
**Bevis:** $\forall n: 3\cdot n = n + n + n$ med +.1, +.2, ·.1, ·.2, n.1–n.3.

**Metode:** [[Oppskrift – Peano-bevis]] (del A)

> [!tip]- Hint
> Pakk ut $3 = s(s(s(0)))$ og bruk ·.2 tre ganger.

> [!success]- Løsning
> $$\begin{aligned}3\cdot n &= s(2)\cdot n = s(s(1))\cdot n = s(s(s(0)))\cdot n && n.3, n.2, n.1\\ &= s(s(0))\cdot n + n && \cdot.2\\ &= s(0)\cdot n + n + n && \cdot.2\\ &= 0\cdot n + n + n + n && \cdot.2\\ &= 0 + n + n + n && \cdot.1\\ &= n + n + n && +.1\end{aligned}$$

## 2022 – Oppgave 1: sannhetstabell og inferenser
**Teorem:** $[(p\land\neg q)\land r]\Rightarrow[(p\land r)\lor q]$

> [!tip]- Hint
> (b): Flytt $\neg q$ bakerst med assosiativitet/kommutativitet, kast den (conj. simpl.), legg til $q$ (disj. ampl.).

> [!success]- Løsning
> **(a)** $P_1 = (p\land\neg q)\land r$ er bare T i raden $p$=T, $q$=F, $r$=T. Der er $P_2 = (p\land r)\lor q$ = T. I alle andre rader er $P_1$ = F, så implikasjonen er T. Alle rader T.
> **(b)**
> $$\begin{aligned}(p\land\neg q)\land r &\equiv p\land(\neg q\land r) && \text{assoc.}\\ &\equiv p\land(r\land\neg q) && \text{comm.}\\ &\equiv(p\land r)\land\neg q && \text{assoc.}\\ &\Rightarrow p\land r && \text{conj. simpl.}\\ &\Rightarrow(p\land r)\lor q && \text{disj. ampl.}\end{aligned}$$
