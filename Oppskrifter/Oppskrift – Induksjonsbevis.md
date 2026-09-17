---
tags: [oppskrift, tema/02]
---
# Oppskrift – Induksjonsbevis

**Brukes på:** eksamen oppg. 2. Se [[Mathematical induction]], [[Strong induction]], [[Structural induction]].

## Velg riktig type

| Påstanden handler om … | Type |
|---|---|
| alle $n\ge n_0$, og steget trenger bare $n$ | vanlig induksjon |
| en følge som ser 2 steg tilbake | [[Strong induction\|sterk]], **2 startsteg** |
| strenger $s$ | [[Structural induction\|strukturell]]: $\varepsilon$ og $t\circ a$ |
| Peano-tall | start $0$, steg $s(k)$ |

## Mal (skriv det nøyaktig slik)
1. **Induction start:** Prove for $n = n_0$. [utregning]
2. **Induction assumption:** Assume $S(k)$. [skriv formelen]
3. **Induction step:** Prove $S(k+1)$.
   - Start fra venstresiden av $S(k+1)$.
   - Omform til noe som inneholder venstresiden av $S(k)$.
   - Erstatt med antagelsen – **merk linja** «by induction assumption».
   - Omform til høyresiden av $S(k+1)$.
4. «This concludes the proof.»

> [!example] Summen av partall: $2 + 4 + \dots + 2n = n(n+1)$
> - Start $n = 1$: $2 = 1\cdot 2$ ✔
> - Antagelse: $2 + \dots + 2k = k(k+1)$
> - Steg: $2 + \dots + 2k + 2(k+1) = k(k+1) + 2(k+1) = (k+1)(k+2)$ ✔

> [!casio] Sjekk formelen før du beviser
> TABLE: $Y_1 = X(X+1)$. RECUR: $a_{n+1} = a_n + 2(n+1)$, $a_1 = 2$. Sammenlign tabellene for $n = 1..10$.

## Typiske feller
- Å anta det du skal bevise (for alle $n$) i stedet for for én $k$.
- Glemme startsteg nr. 2 ved sterk induksjon.
- Ikke vise hvor antagelsen brukes.
