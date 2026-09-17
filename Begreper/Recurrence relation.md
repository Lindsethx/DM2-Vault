---
aliases: [rekurrensrelasjon, rekurrensligning, differensligning, recurrence, initial conditions, initialbetingelser, startverdier, closed form, lukket form, eksplisitt formel, initial value problem]
tags: [begrep, tema/07]
---
# Recurrence relation (rekurrensrelasjon)

> [!abstract] Kort sagt
> En ligning som definerer $a_n$ ved hjelp av tidligere ledd $a_{n-1}, a_{n-2},\dots$ Å **løse** den betyr å finne en **lukket form** – en formel for $a_n$ direkte i $n$.

## Begreper
- **Orden:** hvor langt tilbake den ser. $a_n = 3a_{n-1} - 2a_{n-2}$ har orden 2.
- **Lineær:** leddene $a_{n-k}$ opptrer bare i første potens.
- **Homogen:** ingen ledd uten $a$ (høyresiden er 0). Se [[Linear homogeneous recurrence]].
- **Konstante koeffisienter:** tallene foran $a_{n-k}$ avhenger ikke av $n$.
- **Initialbetingelser:** $a_0, a_1, \dots$ – trengs like mange som ordenen for å bestemme konstantene.
- **Initial value problem:** rekurrens + startverdier.

## Løsningsmetode (oversikt)
```mermaid
graph TD
  A[Rekurrens] --> B{Homogen?}
  B -->|ja| C[Karakteristisk ligning]
  B -->|nei| D[Homogen del + partikulær løsning]
  C --> E{Røtter}
  E -->|to ulike reelle| F[c1 r1^n + c2 r2^n]
  E -->|dobbelrot| G[c1 r^n + c2 n r^n]
  E -->|komplekse| H[k^n c1 cos nθ + c2 sin nθ]
  F --> I[Bruk startverdier → c1, c2]
  G --> I
  H --> I
```

> [!casio] Casio
> - Røtter: EQUA → POLY → grad 2
> - Konstanter: EQUA → SIML (2 ukjente)
> - Sjekk svaret: RECUR-tabell vs. formelen i TABLE
> Se [[00 Casio-guide#Rekurrensrelasjoner|Casio-guide]].

## Se også
[[Oppskrift – Løse lineær rekurrens]] · [[Characteristic equation]] · [[Recursive definition]]
