---
tags: [oppskrift, tema/07]
---
# Oppskrift – Løse lineær rekurrens (orden 2)

**Brukes på:** eksamen oppg. 7 (hvert år). Se [[Recurrence relation]].

## Steg
1. **Skriv på standardform:** $a_n + Ba_{n-1} + Ca_{n-2} = q(n)$.
2. **Karakteristisk ligning:** $r^2 + Br + C = 0$. Løs.
3. **Generell homogen løsning:**

   | Røtter | Form |
   |---|---|
   | $r_1\ne r_2$ reelle | $c_1r_1^n + c_2r_2^n$ |
   | $r$ dobbel | $c_1r^n + c_2nr^n$ |
   | $x\pm iy = ke^{\pm i\theta}$ | $k^n(c_1\cos n\theta + c_2\sin n\theta)$ |

4. **Ikke-homogen?** Legg til partikulær løsning (gitt eller gjettet).
5. **Startverdier:** sett inn $n = 0$ og $n = 1$ → to ligninger → $c_1, c_2$.
6. **Skriv svaret** og **sjekk** $a_2$ mot rekurrensen.

> [!casio] Hele oppgaven på kalkulatoren
> 1. **Røtter:** MENU → EQUA → F2 (POLY) → F1 (grad 2) → skriv $1, B, C$ → F1 (SOLV).
>    - Komplekse: SHIFT MENU → Complex Mode → `r∠θ` gir $k$ og $\theta$ direkte (Angle = Rad).
> 2. **Konstanter:** EQUA → F1 (SIML) → 2 ukjente → skriv koeffisientene:
>    - $n=0$: $c_1 + c_2 = a_0$
>    - $n=1$: $r_1c_1 + r_2c_2 = a_1$
> 3. **Sjekk:** RECUR med rekurrensen + TABLE med $Y_1$ = din formel. Samme tall for X = 0..6 → riktig.

> [!example] $a_n - 2a_{n-1} - 3a_{n-2} = 0$, $a_0 = 0$, $a_1 = 1$ (eksamen 2023)
> $r^2 - 2r - 3 = 0\Rightarrow r = 3, -1$. $a_n = A3^n + B(-1)^n$.
> $A + B = 0$, $3A - B = 1\Rightarrow A = \tfrac14$, $B = -\tfrac14$.
> $a_n = \tfrac14\big(3^n - (-1)^n\big)$

## Feller
- Fortegn når du flytter ledd over likhetstegnet.
- Dobbelrot: glemme $n$ i andre ledd.
- Komplekse røtter: feil kvadrant for $\theta$.
