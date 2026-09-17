---
tags: [eksamen, tema/07]
---
# 7 · Eksamensoppgaver – Rekurrensrelasjoner

[[07 Rekurrensrelasjoner|← Teori]] · [[07 Øvingsoppgaver|Øvingsoppgaver]] · [[07 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 7: finn rekurrensen
$c_n = (3+\sqrt{13})^n + (3-\sqrt{13})^n$. Finn en 2. ordens lineær homogen rekurrens med konstante koeffisienter.

**Metode:** [[Oppskrift – Finn rekurrens fra løsning]]

> [!success]- Løsning
> $r_1 + r_2 = 6$, $r_1r_2 = 9 - 13 = -4$ → $c_n - 6c_{n-1} - 4c_{n-2} = 0$.

## 2024 – Oppgave 7: dobbelrot
$a_n - 4a_{n-1} + 4a_{n-2} = 0$, $a_0 = 0$, $a_1 = 1$.

> [!success]- Løsning
> $r = 2$ (dobbel). $a_n = A2^n + Bn2^n$. $A = 0$, $2B = 1$. $a_n = n\,2^{n-1}$.

## 2023 – Oppgave 7: vis at følgen er økende
$a_n - 2a_{n-1} - 3a_{n-2} = 0$, $a_0 = 0$, $a_1 = 1$. Vis $a_{n+1} > a_n$.

> [!tip]- Hint
> To veier: (1) sterk induksjon med $a_N = 2a_{N-1} + 3a_{N-2}$, eller (2) løs og se på $a_{n+1} - a_n$.

> [!success]- Løsning (vei 2)
> $r = 3, -1$. $a_n = \tfrac14(3^n - (-1)^n)$.
> $a_{n+1} - a_n = \tfrac14(3^{n+1} - 3^n - (-1)^{n+1} + (-1)^n) = \tfrac12(3^n + (-1)^n)$.
> $n = 0$: $1 > 0$. $n > 0$: $3^n > 1$ så $3^n\pm1 > 0$. ✔
>
> (Løsningsforslagets vei 1 skriver $a_N = 3a_{N-1} + 2a_{N-2}$ – koeffisientene er byttet om. Riktig er $2a_{N-1} + 3a_{N-2}$, men argumentet virker likt.)

## 2022 – Oppgave 7: periodisk
$a_{n+2} - \sqrt3\,a_{n+1} + a_n = 0$, $a_0 = 1$, $a_1 = 0$. Vis periodisk og finn minste periode.

> [!success]- Løsning
> $r = \tfrac{\sqrt3}2\pm\tfrac i2 = e^{\pm i\pi/6}$, $k = 1$.
> $a_n = A\cos\tfrac{n\pi}6 + B\sin\tfrac{n\pi}6$. $A = 1$. $\tfrac{\sqrt3}{2} + \tfrac B2 = 0\Rightarrow B = -\sqrt3$.
> Periode $= 2\pi/(\pi/6) = 12$.
> > [!casio] RECUR: $a_{n+2} = \sqrt3 a_{n+1} - a_n$, End = 24 → verdiene gjentar seg etter 12.

## 2021 – Oppgave 13: ikke-homogen
$a_n - 5a_{n-1} + 6a_{n-2} = 2n - 7$. Verifiser $a_n^p = n$ og finn alle løsninger.

> [!success]- Løsning
> $n - 5(n-1) + 6(n-2) = 2n - 7$ ✔. Homogen: $A2^n + B3^n$. Alle: $a_n = A2^n + B3^n + n$.
