---
tags: [eksamen, tema/02]
---
# 2 · Eksamensoppgaver – Induksjon og rekursjon

[[02 Induksjon og rekursjon|← Teori]] · [[02 Øvingsoppgaver|Øvingsoppgaver]] · [[02 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 2: induksjon over strenger
Definisjoner: $l(\varepsilon) = 0$, $l(s\circ a) = l(s) + 1$, $D(\varepsilon) = \varepsilon$, $D(s\circ a) = (D(s)\circ a)\circ a$. Bevis $\forall s: l(D(s)) = 2\cdot l(s)$.

**Metode:** [[Structural induction]] · [[Oppskrift – Induksjonsbevis]]

> [!tip]- Hint
> Steg: bruk D.2, så l.2 **to ganger**, så antagelsen.

> [!success]- Løsning
> Full løsning står i [[Structural induction]]. Nøkkellinjene:
> $l(D(t\circ a)) = l((D(t)\circ a)\circ a) = l(D(t)) + 1 + 1 = 2l(t) + 2 = 2(l(t) + 1) = 2\,l(t\circ a)$

## 2024 – Oppgave 2: Peano-induksjon
Bevis $\forall n: n + 1 = s(n)$.

> [!success]- Løsning
> - Start: $0 + 1 \overset{+.1}{=} 1 \overset{n.1}{=} s(0)$
> - Antagelse: $k + 1 = s(k)$
> - Steg: $s(k) + 1\overset{+.2}{=} s(k + 1)\overset{\text{ant.}}{=} s(s(k))$

## 2023 – Oppgave 2: Peano-induksjon
Bevis $\forall n: n\cdot 0 = 0$. (Du kan ikke bruke kommutativitet.)

> [!success]- Løsning
> - Start: $0\cdot 0\overset{\cdot.1}{=} 0$
> - Antagelse: $k\cdot 0 = 0$
> - Steg: $s(k)\cdot 0\overset{\cdot.2}{=} k\cdot 0 + 0\overset{\text{ant.}}{=} 0 + 0\overset{+.1}{=} 0$
>
> (Løsningsforslaget har en skrivefeil i antagelsen: «$k\cdot 0 = k$» skal være «$= 0$».)

## 2022 – Oppgave 2: sterk induksjon
$s_0 = 1$, $s_1 = 2$, $s_{n+2} = s_n + 2$. Bevis $s_i < s_{i+1}$ for alle $i$.

> [!tip]- Hint
> Rekursjonen ser **to** steg tilbake → sjekk både $i = 0$ og $i = 1$.

> [!success]- Løsning
> Start: $s_0 = 1 < 2 = s_1$ og $s_1 = 2 < 3 = s_2$.
> Steg: anta for alle $i\le n$. For $n = m + 1$: $s_{m+2} < s_{m+3}\iff s_m + 2 < s_{m+1} + 2\iff s_m < s_{m+1}$ – sant ved antagelsen.

## 2021 – Oppgave 1: definer rekursivt
$s_i = (2i + 1)\bmod 4$.

> [!success]- Løsning
> Følgen er $1, 3, 1, 3, \dots$: $s_0 = 1$, $s_{n+1} = 4 - s_n$.

## 2021 – Oppgave 2: induksjon med reelle tall
Bevis $(ab)^n = a^nb^n$ for $n > 0$.

> [!success]- Løsning
> Start $n = 1$: $(ab)^1 = ab = a^1b^1$.
> Steg: $(ab)^{k+1} = (ab)^k(ab) = a^kb^k\,ab = a^ka\,b^kb = a^{k+1}b^{k+1}$ (def., antagelse, kommutativitet, def.)

## 2023 – Oppgave 9: Bézout (hører også til kap. 9)
Hvor mange heltallsløsninger har $28x + 32y = 4$?

> [!success]- Løsning
> Utvidet Euklid gir f.eks. $(-1, 1)$ og $(7, -6)$. Er $(x,y)$ en løsning, er $(x + 32, y - 28)$ også det → **uendelig mange**.
