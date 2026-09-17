---
tags: [oppskrift, tema/12]
---
# Oppskrift – Paritetssjekkmatrise og syndrom

**Brukes på:** eksamen oppg. 12 (hvert år). Se [[Parity check matrix]] og [[Syndrome]].

## Steg
1. **Del opp $G = [I_k\mid A]$.** Skriv $A$ ($k\times(n-k)$).
2. **$H = [A^T\mid I_{n-k}]$.** Rad $i$ i $A^T$ = kolonne $i$ i $A$.
3. **(Sjekk: $GH^T = 0$ mod 2.)**
4. **Syndrom av $r$:** $S = Hr^T$ = sum av kolonnene i $H$ der $r$ har 1 (mod 2).
5. **Tolk:**
   - $S = 0$ ⟺ $r$ er kodeord
   - $S$ = kolonne $i$ i $H$ → mest sannsynlig feil i bit $i$ (hvis kolonnen er unik)

## Kan vi oppdage/rette alle 1-bits-feil?

| Kolonnene i $H$ | Oppdage | Rette |
|---|---|---|
| har en nullkolonne | ✘ | ✘ |
| alle ≠ 0, men to er like | ✔ | ✘ |
| alle ≠ 0 og alle forskjellige | ✔ | ✔ |

Og: $2^{n-k}\ge n + 1$ er nødvendig for å rette alle 1-bits-feil ([[Coset leader decoding]]).

> [!example] Eksamen 2024b
> $G = \begin{pmatrix}1&0&0&1&1&0\\0&1&0&1&0&1\\0&0&1&1&1&1\end{pmatrix}$ → $A = \begin{pmatrix}1&1&0\\1&0&1\\1&1&1\end{pmatrix}$ → $A^T = \begin{pmatrix}1&1&1\\1&0&1\\0&1&1\end{pmatrix}$
> $H = \begin{pmatrix}1&1&1&1&0&0\\1&0&1&0&1&0\\0&1&1&0&0&1\end{pmatrix}$
> $r = 101001$: kolonne 1 + 3 + 6 = $(1,1,0) + (1,1,1) + (0,0,1) = (2,2,2)\equiv(0,0,0)$ → kodeord.

> [!casio] Casio
> Mat A = $H$, Mat B = $r$ som kolonnevektor. `Mat A × Mat B` → les mod 2.
> `Trn Mat C` gir $A^T$ hvis Mat C = $A$.
