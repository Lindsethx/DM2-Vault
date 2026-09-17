---
tags: [oppskrift, tema/11, tema/12]
---
# Oppskrift – List kodeord og finn $d_{min}$

**Brukes på:** eksamen oppg. 11 (hvert år), øving 11–12. Se [[Minimum distance]].

## Steg
1. **Er det en gruppekode?** Gitt ved generatormatrise / lineære sjekkbits → ja.
2. **List alle ikke-null meldinger** ($2^k - 1$ stk).
3. **Regn kodeordene:** $w\cdot G$ = sum (XOR) av radene i $G$ der $w$ har 1.
4. **Vekt** av hvert kodeord.
5. **$d_{min}$ = minste vekt** (gruppekode). Ellers: minste parvis avstand.
6. **Konklusjon:**
   - oppdager alle feil av vekt $\le d_{min} - 1$
   - retter alle feil av vekt $\le\lfloor(d_{min} - 1)/2\rfloor$
7. **«Nei»-spørsmål** → gi eksempel: send $0\cdots0$, feil $e$ = et kodeord av vekt $d_{min}$.

> [!example] Eksamen 2023: velg beste $G$
> $G_2$ gir kodeord med minste vekt 3. $G_1$ har $[010]\cdot G_1 = 010010$ (vekt 2), $G_3$ har $[101]\cdot G_3 = 101000$ (vekt 2). Velg $G_2$ – oppdager feil av vekt ≤ 2.

> [!casio] Casio – alle kodeord på én gang
> 1. Mat A = alle meldinger som rader. For $k = 3$: $7\times3$
>    $\begin{pmatrix}0&0&1\\0&1&0\\0&1&1\\1&0&0\\1&0&1\\1&1&0\\1&1&1\end{pmatrix}$
> 2. Mat B = $G$.
> 3. `Mat A × Mat B` → $7\times n$. Hver rad er et kodeord **før mod 2**: partall → 0, oddetall → 1.
> 4. Tell oddetallene i hver rad = vekt.
>
> Tips: lagre Mat A for $k = 3$ og $k = 4$ én gang – de er de samme i alle oppgaver.
