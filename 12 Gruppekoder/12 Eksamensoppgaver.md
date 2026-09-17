---
tags: [eksamen, tema/12]
---
# 12 · Eksamensoppgaver – Gruppekoder

[[12 Gruppekoder|← Teori]] · [[12 Øvingsoppgaver|Øvingsoppgaver]] · [[12 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 11: kan vekt-2-feil oppdages?
$G = \begin{pmatrix}1&0&0&1&1&0\\0&1&0&0&0&1\\0&0&1&1&1&1\end{pmatrix}$. Nei → gi $m$ og $e$ med $r = m + e$ kodeord.

**Metode:** [[Oppskrift – Kodeord og d_min]]

> [!success]- Løsning
> Kodeord: $001111, 010001, 011110, 100110, 101001, 110111, 111000$. Min vekt 2 → $d_{min} = 2$ → **nei**.
> Eksempel: $m = 000000$, $e = 010001$.

## 2025 – Oppgave 12: syndrom
$G = \begin{pmatrix}1&0&0&1&0\\0&1&0&0&1\\0&0&1&1&1\end{pmatrix}$, $r = 11110$.

**Metode:** [[Oppskrift – Paritetsmatrise og syndrom]]

> [!success]- Løsning
> $H = \begin{pmatrix}1&0&1&1&0\\0&1&1&0&1\end{pmatrix}$, $Hr^T = (1,0)^T\ne 0$ → ikke kodeord.

## 2024 – Oppgave 11: konstruer $G$ som retter 1-bits-feil + syndrom
> [!success]- Løsning
> $G = \begin{pmatrix}1&0&0&1&1&0\\0&1&0&1&0&1\\0&0&1&1&1&1\end{pmatrix}$, $d_{min} = 3$.
> $H = \begin{pmatrix}1&1&1&1&0&0\\1&0&1&0&1&0\\0&1&1&0&0&1\end{pmatrix}$, syndrom av $101001$: $(0,0,0)^T$ – kodeord.

## 2024 – Oppgave 12: kan ikke rette alle 1-bits-feil ($n = 5$, $k = 3$)
**Metode:** [[Coset leader decoding]]

> [!success]- Løsning
> $|(\mathbb Z/2)^5| = 32$, $|C| = 8$ → 4 sideklasser. Men 5 ulike vekt-1-feil (+ nullfeilen) → to vekt-1-feil $e\ne e'$ må ha samme sideklasse → $c + e = c' + e'$ for $c\ne c'$ → kan ikke skilles.

## 2023 – Oppgave 11: velg beste $G$ for deteksjon
> [!success]- Løsning
> $G_2$ (min vekt 3). $G_1$ og $G_3$ har kodeord av vekt 2. Se [[Oppskrift – Kodeord og d_min]].

## 2023 – Oppgave 12: syndromer for vekt-1-feil
$G = \begin{pmatrix}1&0&0&1&0&1\\0&1&0&0&1&0\\0&0&1&1&1&1\end{pmatrix}$

> [!success]- Løsning
> $H = \begin{pmatrix}1&0&1&1&0&0\\0&1&1&0&1&0\\1&0&1&0&0&1\end{pmatrix}$. Syndromene er kolonnene: $101, 010, 111, 100, 010, 001$.
> Alle ≠ 0 → alle vekt-1-feil **oppdages**. Kolonne 2 = kolonne 5 → kan **ikke rettes**.

## 2022 – Oppgave 11: $G$ fra formler + syndrom
$w_4 = w_1 + w_2$, $w_5 = w_1 + w_3$, $w_6 = w_1 + w_2 + w_3$. Syndrom av $100010$.

> [!success]- Løsning
> $G = \begin{pmatrix}1&0&0&1&1&1\\0&1&0&1&0&1\\0&0&1&0&1&1\end{pmatrix}$, $H = \begin{pmatrix}1&1&0&1&0&0\\1&0&1&0&1&0\\1&1&1&0&0&1\end{pmatrix}$, syndrom $(1,0,1)^T$.

## 2022 & 2021 – Oppgave 12 / 22: $G$ med $d_{min}\ge 3$
> [!success]- Løsning
> Se [[Oppskrift – Konstruere G med dmin 3]]. Løsningsforslagets eksempel: $A$-rader $111, 110, 101$.
