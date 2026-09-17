---
tags: [øving, tema/07]
---
# 7 · Øvingsoppgaver – Rekurrensrelasjoner

[[07 Rekurrensrelasjoner|← Teori]] · [[07 Eksamensoppgaver|Eksamensoppgaver]] · [[07 Cheatsheet|Cheatsheet]]

## Oppvarming

### 7.1 Karakteristisk ligning (lett)
Skriv karakteristisk ligning og røtter: a) $a_n = 5a_{n-1} - 6a_{n-2}$  b) $a_n = 6a_{n-1} - 9a_{n-2}$  c) $a_n = -a_{n-2}$

> [!success]- Løsning
> a) $r^2 - 5r + 6 = 0$, $r = 2, 3$  b) $r^2 - 6r + 9 = 0$, $r = 3$ (dobbel)  c) $r^2 + 1 = 0$, $r = \pm i$

### 7.2 To ulike røtter (lett)
$a_n = 5a_{n-1} - 6a_{n-2}$, $a_0 = 1$, $a_1 = 4$.

> [!success]- Løsning
> $a_n = c_12^n + c_23^n$. $c_1 + c_2 = 1$, $2c_1 + 3c_2 = 4$ → $c_1 = -1$, $c_2 = 2$.
> $a_n = 2\cdot3^n - 2^n$
> > [!casio] EQUA → SIML → 2 ukjente: `1 1 1` og `2 3 4` → $x = -1$, $y = 2$

### 7.3 Dobbelrot (lett)
$a_n = 6a_{n-1} - 9a_{n-2}$, $a_0 = 1$, $a_1 = 6$.

> [!success]- Løsning
> $a_n = (c_1 + c_2n)3^n$. $c_1 = 1$. $3(1 + c_2) = 6\Rightarrow c_2 = 1$.
> $a_n = (1 + n)3^n$

### 7.4 Komplekse røtter (middels)
$a_n = -a_{n-2}$, $a_0 = 1$, $a_1 = 1$. Finn lukket form og perioden.

> [!tip]- Hint
> $\pm i = e^{\pm i\pi/2}$, $k = 1$.

> [!success]- Løsning
> $a_n = c_1\cos\tfrac{n\pi}{2} + c_2\sin\tfrac{n\pi}{2}$. $n = 0$: $c_1 = 1$. $n = 1$: $c_2 = 1$.
> $a_n = \cos\tfrac{n\pi}2 + \sin\tfrac{n\pi}2$ → $1, 1, -1, -1, 1, \dots$ Periode 4.

### 7.5 Første orden (lett)
$a_n = 3a_{n-1} + 2$, $a_0 = 1$.

> [!success]- Løsning
> $a_n = 2\cdot 3^n - 1$. Se [[First-order recurrence]].

### 7.6 Baklengs (middels)
Finn en lineær homogen rekurrens av orden 2 med løsning $c_n = 2^n + 5^n$.

> [!success]- Løsning
> $c_n - 7c_{n-1} + 10c_{n-2} = 0$. Se [[Oppskrift – Finn rekurrens fra løsning]].

### 7.7 Ikke-homogen (middels)
$a_n - 5a_{n-1} + 6a_{n-2} = 4$. Finn alle løsninger.

> [!success]- Løsning
> Partikulær: $a_n = D$: $2D = 4$, $D = 2$. Alle løsninger: $a_n = A\,2^n + B\,3^n + 2$.

## Fra øving 7 (kursets oppgaver)

> [!info] Oppgavetekstene er rekonstruert fra løsningsforslaget
> Sjekk mot originalen hvis noe ser rart ut.

### Ø7.1
$a_1 = 1$, $a_{n+1} = 2a_n + 1$. Finn $a_n$.

> [!success]- Løsning
> Binært: $1, 11, 111, \dots$ → $a_n = 2^n - 1$.

### Ø7.2
$a_n = \frac{n}{n+1}a_{n-1} + 1$, $a_0 = 1$.

> [!tip]- Hint
> Gang med $(n+1)$ og se på $b_n = (n+1)a_n$.

> [!success]- Løsning
> $a_n = \frac{n+2}{2}$. Se [[First-order recurrence]].

### Ø7.3
$a_n + 2a_{n-1} + 2a_{n-2} = 0$, $a_0 = 1$, $a_1 = 3$.

> [!success]- Løsning
> $a_n = (\sqrt2)^n\left(\cos\tfrac{3n\pi}{4} + 4\sin\tfrac{3n\pi}4\right)$. Full utregning i [[Complex roots case]].
> > [!casio] Complex Mode `r∠θ`: EQUA POLY `1, 2, 2` → `1.414∠2.356` og `1.414∠-2.356`. $2.356/\pi = 0.75$.
