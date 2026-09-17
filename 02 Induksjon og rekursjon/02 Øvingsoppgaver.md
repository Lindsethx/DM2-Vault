---
tags: [øving, tema/02]
---
# 2 · Øvingsoppgaver – Induksjon og rekursjon

[[02 Induksjon og rekursjon|← Teori]] · [[02 Eksamensoppgaver|Eksamensoppgaver]] · [[02 Cheatsheet|Cheatsheet]]

## Oppvarming

### 2.1 Summen av oddetall (lett)
Bevis ved induksjon: $1 + 3 + 5 + \dots + (2n - 1) = n^2$ for $n\ge 1$.

> [!tip]- Hint
> I steget: legg til neste oddetall $2(k+1) - 1 = 2k + 1$ på begge sider.

> [!success]- Løsning
> - **Start** $n = 1$: $1 = 1^2$ ✔
> - **Antagelse:** $1 + \dots + (2k-1) = k^2$
> - **Steg:** $1 + \dots + (2k-1) + (2k+1) = k^2 + 2k + 1 = (k+1)^2$ ✔

### 2.2 Definer rekursivt (lett)
a) $s_i = 3i + 2$  b) $s_i = i\bmod 3$  c) $s_i = 2^i$

> [!success]- Løsning
> a) $s_0 = 2$, $s_{n+1} = s_n + 3$
> b) $s_0 = 0$, $s_{n+1} = \begin{cases}s_n + 1 & s_n < 2\\ 0 & s_n = 2\end{cases}$ (eller $s_0 = 0, s_1 = 1, s_2 = 2, s_{n+3} = s_n$)
> c) $s_0 = 1$, $s_{n+1} = 2s_n$

### 2.3 Regn ut en rekursiv følge (quiz-stil)
$f(0) = 2$, $f(1) = 1$, $f(n+2) = 2f(n+1) - f(n) + 1$. Finn $f(6)$.

> [!tip]- Hint
> Ett ledd om gangen. Eller bruk RECUR på kalkulatoren.

> [!success]- Løsning
> $f(2) = 2 - 2 + 1 = 1$, $f(3) = 2 - 1 + 1 = 2$, $f(4) = 4 - 1 + 1 = 4$, $f(5) = 8 - 2 + 1 = 7$, $f(6) = 14 - 4 + 1 = 11$.
> > [!casio] RECUR: $a_{n+2} = 2a_{n+1} - a_n + 1$, $a_0 = 2$, $a_1 = 1$, End = 6 → siste rad 11.

### 2.4 Peano: $n + 0 = n$ (middels)
Bevis ved induksjon med +.1 og +.2.

> [!tip]- Hint
> Variabelen står til venstre, men 0 til høyre – +.1 hjelper ikke direkte for $n\ne0$. Induksjon på $n$.

> [!success]- Løsning
> - Start: $0 + 0 = 0$ (+.1)
> - Antagelse: $k + 0 = k$
> - Steg: $s(k) + 0 \overset{+.2}{=} s(k + 0) \overset{\text{ant.}}{=} s(k)$ ✔

### 2.5 Strukturell induksjon (middels)
La $c(s)$ = antall a-er i $s$: $c(\varepsilon) = 0$, $c(s\circ l) = c(s) + 1$ hvis $l = a$, ellers $c(s)$. Bevis $c(s)\le l(s)$.

> [!tip]- Hint
> Steget har to tilfeller: $l = a$ og $l\ne a$.

> [!success]- Løsning
> - Start: $c(\varepsilon) = 0\le 0 = l(\varepsilon)$
> - Antagelse: $c(t)\le l(t)$
> - Steg, $l = a$: $c(t\circ a) = c(t) + 1\le l(t) + 1 = l(t\circ a)$
> - Steg, $l\ne a$: $c(t\circ l) = c(t)\le l(t) < l(t) + 1 = l(t\circ l)$

### 2.6 Velordning (lett)
Finn minste element i $\{n\in\mathbb N : n^2 > 50\}$ og i $\{n\in\mathbb N: 7\mid n \land n > 30\}$.

> [!success]- Løsning
> $8$ og $35$.

### 2.7 Tallbaser (lett)
a) $45_{10}$ til base 2 og base 5  b) $2A_{16}$ til base 10  c) I hvilken base er $24_{10} = 13_b$?

> [!success]- Løsning
> a) $101101_2$, $140_5$  b) $42$  c) $b + 3 = 24\Rightarrow b = 21$

### 2.8 GCD og Bézout (middels)
Finn $\gcd(26, 11)$ og heltall $x, y$ med $26x + 11y = \gcd(26,11)$.

> [!tip]- Hint
> Matrisemetoden: [[Oppskrift – GCD, LCM og Bézout]].

> [!success]- Løsning
> $\gcd = 1$, $x = 3$, $y = -7$: $78 - 77 = 1$ ✔

## Fra øving 2 (kursets oppgaver)

### Ø2.1 Summen av partall
Bevis $2 + 4 + \dots + 2n = n(n+1)$.

> [!success]- Løsning
> Start $n = 1$: $2 = 1\cdot 2$. Steg: $k(k+1) + 2(k+1) = (k+1)(k+2)$.

### Ø2.2 Tallbaser
Skriv $123_{10}$ i base 8 og 15. Finn en base der alderen din er 13.

> [!success]- Løsning
> $173_8$, $83_{15}$. Base = alder − 3.

### Ø2.3 GCD/LCM/primtall
For 468 og 663: GCD, LCM og primtallsfaktorisering.

> [!success]- Løsning
> $468 = 2^2\cdot 3^2\cdot 13$, $663 = 3\cdot 13\cdot 17$
> $\gcd = 3\cdot 13 = 39$, $\operatorname{lcm} = 2^2\cdot 3^2\cdot 13\cdot 17 = 7956$
> > [!casio] `GCD(468,663)` → 39, `LCM(468,663)` → 7956

### Ø2.4 Projeksjon
$P(\varepsilon) = \varepsilon$, $P(s\circ l) = P(s)\circ l$ hvis $l\in A'$, ellers $P(s)$. Bevis $P(P(s)) = P(s)$.

> [!tip]- Hint
> Strukturell induksjon på $s$. Del steget i $l\in A'$ og $l\notin A'$. I første tilfelle: $P(P(t)\circ l) = P(P(t))\circ l$ fordi $l\in A'$.

> [!success]- Løsning
> - Start: $P(P(\varepsilon)) = P(\varepsilon)$ ✔
> - Antagelse: $P(P(t)) = P(t)$
> - Steg, $l\in A'$: $P(P(t\circ l)) = P(P(t)\circ l) = P(P(t))\circ l = P(t)\circ l = P(t\circ l)$
> - Steg, $l\notin A'$: $P(P(t\circ l)) = P(P(t)) = P(t) = P(t\circ l)$
