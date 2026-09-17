---
tags: [oppskrift, tema/01, tema/02]
---
# Oppskrift – Peano-bevis

**Brukes på:** eksamen 2023 oppg. 1–2, 2024 oppg. 2, øving 1. Se [[Peano arithmetic]] og [[Peano axioms]].

## A. Direkte utregning (ingen induksjon)
Brukes når det ene argumentet er et **konkret tall** i venstre posisjon (f.eks. $3\cdot n$, $2+1$, $n^1$).
1. Pakk ut tallet: $3 = s(2) = s(s(1)) = s(s(s(0)))$ (n.3, n.2, n.1).
2. Bruk regel .2 (+.2 / ·.2 / ^.2) gjentatte ganger til venstre argument er $0$.
3. Bruk regel .1.
4. Skriv regelnavn på **hver** linje.

> [!example] $n^1 = n$ (øving 1)
> $$\begin{aligned}n^1 &= n^{s(0)} && n.1\\ &= n^0\cdot n && \hat{}.2\\ &= s(0)\cdot n && \hat{}.1\\ &= 0\cdot n + n && \cdot.2\\ &= 0 + n && \cdot.1\\ &= n && +.1\end{aligned}$$

## B. Induksjon
Brukes når variabelen står i **høyre** posisjon (f.eks. $n\cdot 0$, $n + 1$, $n + 0$) – definisjonene hjelper ikke direkte.
1. **Induction start** $n = 0$: regn ut med definisjonene.
2. **Induction assumption** for $n = k$: skriv det opp.
3. **Induction step** $n = s(k)$: start med $s(k)\ \dots$, bruk .2-regelen for å få $k$ fram, bruk antagelsen (merk linja!), fullfør.

> [!example] $n\cdot 0 = 0$ (eksamen 2023)
> - Start: $0\cdot 0 = 0$ (·.1)
> - Antagelse: $k\cdot 0 = 0$
> - Steg: $s(k)\cdot 0 = k\cdot 0 + 0$ (·.2) $= 0 + 0$ (antagelse) $= 0$ (+.1)

> [!example] $n + 1 = s(n)$ (eksamen 2024)
> - Start: $0 + 1 = 1$ (+.1) $= s(0)$ (n.1)
> - Antagelse: $k + 1 = s(k)$
> - Steg: $s(k) + 1 = s(k+1)$ (+.2) $= s(s(k))$ (antagelse)

## Typiske feller
- Å bruke kommutativitet ($a + b = b + a$) uten at det er bevist.
- Å skrive $s(n) = n + 1$ før det er bevist.
- Å glemme regelnavn.
