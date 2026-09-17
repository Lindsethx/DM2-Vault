---
tags: [kapittel, tema/07]
aliases: [Kapittel 7, Recurrence relations]
---
# 7 · Rekurrensrelasjoner

> [!info] Uke 41 · Grimaldi kap. 10.1–10.4 · Quiz 3 · Eksamen oppg. 7
> [[07 Øvingsoppgaver|Øvingsoppgaver]] · [[07 Eksamensoppgaver|Eksamensoppgaver]] · [[07 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
En [[Recurrence relation|rekurrensrelasjon]] sier hvordan neste ledd regnes fra de forrige. Målet er å finne en **lukket form** – en formel for $a_n$ direkte, uten å regne alle ledd før.

### Hovedverktøyet: gjett $a_n = r^n$
For en [[Linear homogeneous recurrence|lineær homogen rekurrens]] $a_n + Ba_{n-1} + Ca_{n-2} = 0$ gir gjetningen $r^n$ den [[Characteristic equation|karakteristiske ligningen]] $r^2 + Br + C = 0$. Røttene bestemmer formen:

| Røtter | Generell løsning |
|---|---|
| [[Distinct roots case\|to ulike reelle]] | $c_1r_1^n + c_2r_2^n$ |
| [[Repeated root case\|dobbelrot]] | $(c_1 + c_2n)r^n$ |
| [[Complex roots case\|komplekse]] $ke^{\pm i\theta}$ | $k^n(c_1\cos n\theta + c_2\sin n\theta)$ |

Konstantene finner du fra startverdiene $a_0$, $a_1$.

For komplekse røtter må du kunne [[Polar form|polarform]]. Er $k = 1$, blir følgen [[Periodic sequence|periodisk]].

### Varianter
- [[Non-homogeneous recurrence|Ikke-homogen]]: løsning = homogen + [[Particular solution|partikulær]]
- [[First-order recurrence|Første orden]]: rull ut eller bruk formel
- **Baklengs:** gitt løsning → finn rekurrensen (eksamen 2025)
- **Bevis egenskaper** (økende, periodisk) – med induksjon eller via lukket form

## Metoder
- [[Oppskrift – Løse lineær rekurrens]]
- [[Oppskrift – Finn rekurrens fra løsning]]

## På eksamen
Oppgave 7: løs initialverdiproblem (2024), finn rekurrens fra løsning (2025), bevis at følgen er økende (2023), periodisitet (2022), ikke-homogen (2021).

> [!casio] Dette kapittelet er der kalkulatoren sparer mest tid
> - Røtter (også komplekse, med $k$ og $\theta$ direkte): EQUA → POLY
> - Konstanter: EQUA → SIML
> - Sjekk svaret: RECUR vs TABLE
>
> Se [[00 Casio-guide#Rekurrensrelasjoner]].
