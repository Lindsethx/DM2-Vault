---
tags: [eksamen, tema/09]
---
# 9 · Eksamensoppgaver – $P_n$ og modulær aritmetikk

[[09 Pn og modulær aritmetikk|← Teori]] · [[09 Øvingsoppgaver|Øvingsoppgaver]] · [[09 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 9: sannsynlighet for $x\in P_{pq}$
Hvorfor er sannsynligheten nær 1 for store primtall $p\ne q$?

> [!success]- Løsning
> $\dfrac{\varphi(pq)}{pq} = \dfrac{(p-1)(q-1)}{pq} = \dfrac{p-1}{p}\cdot\dfrac{q-1}{q}\to 1$.

## 2024 – Oppgave 9: $\varphi$ av toerpotenser
(a) $\varphi(2), \varphi(4), \varphi(8), \varphi(16)$ ved å telle. (b) $\varphi(1024)$.

> [!success]- Løsning
> (a) $\{1\}$, $\{1,3\}$, $\{1,3,5,7\}$, $\{1,3,\dots,15\}$ → 1, 2, 4, 8.
> (b) $1024 = 2^{10}$: alle oddetall → $512$.

## 2023 – Oppgave 9: løsninger av $28x + 32y = 4$
> [!success]- Løsning
> Uendelig mange: $(x + 32k, y - 28k)$. Se [[Bézout's identity]].

## 2022 – Oppgave 9: vis at $P_5$ er syklisk
> [!success]- Løsning
> $2^1 = 2$, $2^2 = 4$, $2^3 = 8\equiv 3$, $2^4 = 16\equiv 1$ → 2 genererer alle fire.

## 2021 – Oppgave 15: $P_8$
(a) Tabell (b) ordener (c) syklisk?
> [!success]- Løsning
> Tabell i [[Cayley table]]. $x^2 = 1$ for alle → ordener 1, 2, 2, 2 → ikke syklisk.

## 2021 – Oppgave 16: $28x\equiv 1\pmod{211}$ med utvidet Euklid
> [!success]- Løsning
> $x = 98$. Utregning i [[Oppskrift – Invers i Pn]].

## 2021 – Oppgave 17: hvorfor bare én slik $x$?
> [!success]- Løsning
> $\gcd(28,211) = 1$ → $28\in P_{211}$. En $x$ med $28x + 211k = 1$ har $\gcd(x,211) = 1$ (felles faktor ville delt 1), så $x\in P_{211}$ er gruppeinversen til 28. Gruppeinverser er entydige.

## 2021 – Oppgave 18: $2257^3\bmod 5$ for hånd
> [!success]- Løsning
> $2257\equiv 2$ → $2^3 = 8\equiv 3$.
