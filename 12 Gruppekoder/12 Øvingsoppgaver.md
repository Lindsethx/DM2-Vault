---
tags: [øving, tema/12]
---
# 12 · Øvingsoppgaver – Gruppekoder

[[12 Gruppekoder|← Teori]] · [[12 Eksamensoppgaver|Eksamensoppgaver]] · [[12 Cheatsheet|Cheatsheet]]

## Oppvarming

### 12.1 Liten generatormatrise (lett)
$G = \begin{pmatrix}1&0&1&1\\0&1&0&1\end{pmatrix}$. List kodeordene og finn $d_{min}$.

> [!success]- Løsning
> $00\to0000$, $10\to1011$, $01\to0101$, $11\to1110$. Min vekt 2 → $d_{min} = 2$.

### 12.2 Paritetssjekkmatrise (lett)
Finn $H$ for $G$ i 12.1 og sjekk $GH^T = 0$.

> [!success]- Løsning
> $A = \begin{pmatrix}1&1\\0&1\end{pmatrix}$, $A^T = \begin{pmatrix}1&0\\1&1\end{pmatrix}$, $H = \begin{pmatrix}1&0&1&0\\1&1&0&1\end{pmatrix}$. $GH^T = 0\pmod2$ ✔

### 12.3 Syndrom (lett)
Med $H$ fra 12.2: syndrom av $r = 1111$ og $r = 0101$.

> [!success]- Løsning
> $1111$: sum av alle kolonner $= (1+0+1+0, 1+1+0+1) = (0, 1)$ → ikke kodeord.
> $0101$: kolonne 2 + 4 $= (0,1) + (0,1) = (0,0)$ → kodeord ✔

### 12.4 Fra formel til $G$ (middels)
$E(w_1w_2w_3) = w_1w_2w_3w_4w_5$ med $w_4 = w_1 + w_3$, $w_5 = w_2 + w_3$. Finn $G$, $H$ og $d_{min}$.

> [!success]- Løsning
> $G = \begin{pmatrix}1&0&0&1&0\\0&1&0&0&1\\0&0&1&1&1\end{pmatrix}$, $H = \begin{pmatrix}1&0&1&1&0\\0&1&1&0&1\end{pmatrix}$.
> Kodeord: $10010$ (2), $01001$ (2), $00111$ (3), $11011$ (4), $10101$ (3), $01110$ (3), $11100$ (3). $d_{min} = 2$.
> (Samme $G$ som eksamen 2025 oppg. 12.)

### 12.5 Kan vi rette? (middels)
For $H$ i 12.4: kan alle 1-bits-feil rettes? Bruk både kolonnene og Lagrange.

> [!success]- Løsning
> Kolonner: $(1,0), (0,1), (1,1), (1,0), (0,1)$ – kolonne 1 = 4 og 2 = 5 → **nei**.
> Lagrange: $2^{5-3} = 4$ sideklasser < $5 + 1 = 6$ → **nei**.

### 12.6 Konstruer (eksamen-stil)
Finn $G$ ($3\times6$) med $d_{min} = 3$. Vis at det stemmer.

> [!success]- Løsning
> Se [[Oppskrift – Konstruere G med dmin 3]].

## Fra øving 12 (kursets oppgaver)

### Ø12.1 (b) $d_{min}$ for $E_2(w) = w\cdot G$
$G = \begin{pmatrix}1&0&0&0&0&1&0&1\\0&1&0&0&1&1&0&1\\0&0&1&0&0&0&1&1\\0&0&0&1&1&0&1&0\end{pmatrix}$

> [!tip]- Hint
> 15 ikke-null kodeord. Radvektene i $A$-delen er 2, 3, 2, 2 – men se på summer av rader.

> [!success]- Løsning
> Minste vekt blant de 15 kodeordene er **3** (f.eks. rad 1: $10000101$). $d_{min} = 3$ → oppdager alle feil av vekt ≤ 2, retter alle av vekt 1.
> > [!casio] Mat A = alle 15 meldinger (15×4), Mat B = $G$. `Mat A × Mat B`, tell oddetall per rad.

> [!warning] Om Ø12.1 (a)
> Formelen i oppgavearket gir 10 bits, men funksjonen skal gi 7. Oppgaven har trolig en trykkfeil – spør foreleser eller hopp over.

### Ø12.2 Største $k$ slik at alle feil av vekt ≤ $k$ oppdages
$C = \{000000, 000100, 000010, 101000, 101010, 000110, 101100, 101110\}$

> [!success]- Løsning
> $C$ er lukket under XOR → gruppekode. $wt(000100) = 1$ → $d_{min} = 1$ → $k = 0$.
