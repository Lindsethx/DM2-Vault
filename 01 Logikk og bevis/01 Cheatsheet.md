---
tags: [cheatsheet, tema/01]
---
# 1 · Cheatsheet – Logikk og bevis

## Mengder

| | Betyr | Sjekk |
|---|---|---|
| $x\in S$ | $x$ står direkte i $S$ | finnes på lista |
| $A\subseteq S$ | alt i $A$ er i $S$ | hvert element **inni** $A$ er på lista |
| $A\subset S$ | $A\subseteq S$, $A\ne S$ | |
| $\lvert\mathcal P(S)\rvert$ | $2^n$ | ekte: $2^n - 1$ |

- $\emptyset\subseteq S$ alltid. $3\subseteq S$ alltid usann.
- $\{xn\}\cap\{yn\} = \{\operatorname{lcm}(x,y)n\}$. $x\mid y\Rightarrow\{xn\}\cup\{yn\} = \{xn\}$.

## Operatorer

| $p$ | $q$ | $\land$ | $\lor$ | $\oplus$ | $\Rightarrow$ | $\Leftrightarrow$ |
|---|---|---|---|---|---|---|
| F | F | F | F | F | T | T |
| T | F | F | T | T | F | F |
| F | T | F | T | T | T | F |
| T | T | T | T | F | T | T |

## Ekvivalenser
- $A\Rightarrow B\equiv\neg A\lor B\equiv\neg B\Rightarrow\neg A$
- $\neg(A\land B)\equiv\neg A\lor\neg B$, $\neg(A\lor B)\equiv\neg A\land\neg B$
- $\neg(A\Rightarrow B)\equiv A\land\neg B$
- $A\Leftrightarrow B\equiv(A\Rightarrow B)\land(B\Rightarrow A)$
- $\neg\forall x P\equiv\exists x\neg P$

## Inferenser

| Navn | Regel |
|---|---|
| Modus ponens | $(A\Rightarrow B)\land A\Rightarrow B$ |
| Syllogism | $(A\Rightarrow B)\land(B\Rightarrow C)\Rightarrow(A\Rightarrow C)$ |
| Disj. syllogism | $(A\lor B)\land\neg B\Rightarrow A$ |
| Conj. simplification | $A\land B\Rightarrow A$ |
| Disj. amplification | $A\Rightarrow A\lor B$ |

## Kvantorer
$\exists x\forall y\,F\Rightarrow\forall y\exists x\,F$ ✔ – motsatt ✘

## Peano

| | |
|---|---|
| Ax.1–2 | $0\in\mathbb N$, $n\in\mathbb N\Rightarrow s(n)\in\mathbb N$ |
| Ax.3 | $s(a) = s(b)\Rightarrow a = b$ |
| Ax.4 | $s(n)\ne 0$ |
| Ax.5 | induksjon |
| +.1 / +.2 | $0 + a = a$ / $s(x) + a = s(x + a)$ |
| ·.1 / ·.2 | $0\cdot a = 0$ / $s(x)\cdot a = x\cdot a + a$ |
| ^.1 / ^.2 | $a^0 = s(0)$ / $a^{s(x)} = a^x\cdot a$ |

- Tall i **venstre** posisjon → regn direkte. Variabel i **høyre** → induksjon.
- Aldri bruk kommutativitet eller $s(n) = n+1$ uten bevis.

## Bevisteknikker
Direkte · tilfeller · moteksempel · induksjon · motsigelse · kontraposisjon

## Feller
- $F\Rightarrow$ alt er T
- Kontraposisjon: neger **og bytt plass**
- Dele på en variabel som kan være 0
- Negativ rest: rund **ned**
