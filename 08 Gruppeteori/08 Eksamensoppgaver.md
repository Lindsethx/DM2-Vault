---
tags: [eksamen, tema/08]
---
# 8 · Eksamensoppgaver – Gruppeteori

[[08 Gruppeteori|← Teori]] · [[08 Øvingsoppgaver|Øvingsoppgaver]] · [[08 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 8: tre tabeller
$G = \{x,y,z,w\}$. Tabeller:

**(1)**

| · | x | y | z | w |
|---|---|---|---|---|
| x | x | y | z | w |
| y | y | z | z | x |
| z | z | w | z | y |
| w | w | x | y | z |

**(2)**

| · | x | y | z | w |
|---|---|---|---|---|
| x | y | x | w | z |
| y | x | y | z | w |
| z | w | z | y | x |
| w | z | w | x | y |

**(3)**

| · | x | y | z | w |
|---|---|---|---|---|
| x | x | y | z | w |
| y | y | w | x | z |
| z | z | x | w | y |
| w | w | z | y | x |

(a) Hvilken er ikke en gruppe? (b) For gruppene: $e$ og orden av $w$. (c) Hvilke er sykliske?

**Metode:** [[Oppskrift – Er tabellen en gruppe]]

> [!tip]- Hint
> Se etter gjentatte elementer i en kolonne. Finn raden som er lik overskriften. Diagonalen gir $g^2$.

> [!success]- Løsning
> (a) **(1)** – tredje kolonne har $z$ tre ganger ($xz = yz$ ⇒ $x = y$).
> (b) (2): $e = y$, $ww = y$ → $|w| = 2$. (3): $e = x$, $ww = x$ → $|w| = 2$.
> (c) (2): alle diagonalelementer er $y = e$ → alle ordener ≤ 2 → ikke syklisk. (3): $y^2 = w$, $y^3 = z$, $y^4 = x$ → $|y| = 4$ → **syklisk**.

## 2024 – Oppgave 8: gruppealgebra
(a) Vis $(ab)^{-1} = b^{-1}a^{-1}$. (b) Forenkle $a(b^{-1}a)^{-1}$.

> [!success]- Løsning
> Se [[Inverse element]]. (b) $= b$.

## 2023 – Oppgave 8: undergrupper av $\mathbb R^\times$
(a) Orden til $\langle 3\rangle$. (b) Vis at en undergruppe har uendelig orden eller orden ≤ 2.

> [!tip]- Hint
> Hva skjer med $|x^n|$ når $|x| > 1$? Når $|x| < 1$? Hvilke $x$ har $|x| = 1$?

> [!success]- Løsning
> (a) $\{3^n : n\in\mathbb Z\}$ – alle ulike → uendelig.
> (b) $|x|\ne 1$ ⇒ potensene er strengt monotone i absoluttverdi ⇒ $\langle x\rangle$ uendelig. $|x| = 1$ ⇒ $x = \pm1$. Så en endelig undergruppe kan bare inneholde $1$ og $-1$: $\{1\}$ eller $\{1,-1\}$.

## 2022 – Oppgave 8: $\mathbb Z/3\times\mathbb Z/3$
(a) Alle sykliske undergrupper. (b) Alle ikke-sykliske.

> [!success]- Løsning
> (a) $\{(0,0)\}$, $\langle(1,0)\rangle$, $\langle(0,1)\rangle$, $\langle(1,1)\rangle$, $\langle(1,2)\rangle$ (hver av orden 3, pluss triviell).
> (b) Lagrange: orden 1, 3 eller 9. Orden 3 er syklisk. Eneste ikke-sykliske: $G$ selv.

## 2021 – Oppgave 14: er $\mathbb Z/2\times\mathbb Z/3$ syklisk?
> [!success]- Løsning
> Ja. $(1,1)$: $(0,2), (1,0), (0,1), (1,2), (0,0)$ → orden 6 = $|G|$.
