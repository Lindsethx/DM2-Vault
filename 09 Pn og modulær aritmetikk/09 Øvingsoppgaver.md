---
tags: [øving, tema/09]
---
# 9 · Øvingsoppgaver – $P_n$ og modulær aritmetikk

[[09 Pn og modulær aritmetikk|← Teori]] · [[09 Eksamensoppgaver|Eksamensoppgaver]] · [[09 Cheatsheet|Cheatsheet]]

## Oppvarming

### 9.1 List $P_n$ (lett)
List elementene og orden: a) $P_{10}$  b) $P_{12}$  c) $P_7$

> [!success]- Løsning
> a) $\{1,3,7,9\}$, 4  b) $\{1,5,7,11\}$, 4  c) $\{1,\dots,6\}$, 6

### 9.2 $\varphi$ (lett)
a) $\varphi(13)$  b) $\varphi(36)$  c) $\varphi(55)$  d) $\varphi(126)$

> [!success]- Løsning
> a) 12  b) $36\cdot\tfrac12\cdot\tfrac23 = 12$  c) $4\cdot10 = 40$  d) 36

### 9.3 Invers ved prøving (lett)
a) $3^{-1}$ i $P_{10}$  b) $7^{-1}$ i $P_{26}$  c) $5^{-1}$ i $P_{12}$

> [!success]- Løsning
> a) $3\cdot7 = 21\equiv1$ → 7  b) $7\cdot 15 = 105\equiv 1$ → 15  c) $5\cdot5 = 25\equiv1$ → 5

### 9.4 Invers med utvidet Euklid (middels)
Finn $11^{-1}$ i $P_{26}$.

> [!tip]- Hint
> Du har allerede $3\cdot 26 - 7\cdot 11 = 1$ fra øving 2.8.

> [!success]- Løsning
> $-7\cdot 11\equiv 1\pmod{26}$ → $11^{-1}\equiv -7\equiv 19$. Sjekk: $11\cdot19 = 209 = 8\cdot26 + 1$ ✔

### 9.5 Store potenser (middels)
a) $3^{100}\bmod 7$  b) $2^{2257}\bmod 5$ (for hånd)

> [!success]- Løsning
> a) $\varphi(7) = 6$, $100\equiv 4$ → $3^4 = 81\equiv 4$
> b) $\varphi(5) = 4$, $2257\equiv 1\pmod4$ → $2^1 = 2$
> > [!casio] `MOD_Exp(3,100,7)` → 4, `MOD_Exp(2,2257,5)` → 2

### 9.6 Syklisk? (middels)
Er $P_{10}$ syklisk? Er $P_{12}$?

> [!success]- Løsning
> $P_{10}$: $3^1 = 3, 3^2 = 9, 3^3 = 27\equiv 7, 3^4 = 21\equiv 1$ → orden 4 → **syklisk**.
> $P_{12}$: $5^2 = 25\equiv1$, $7^2 = 49\equiv1$, $11^2 = 121\equiv 1$ → alle orden ≤ 2 → **ikke syklisk**.

### 9.7 RSA (middels)
$p = 5$, $q = 11$, $x = 3$. Finn $y$, krypter $M = 2$ og dekrypter.

> [!success]- Løsning
> $y = 27$, $c = 8$, $8^{27}\bmod 55 = 2$. Se [[Oppskrift – RSA]].

## Fra øving 9 (kursets oppgaver)

### Ø9.1 Vis at $35\in P_{36}$ og finn inversen
> [!success]- Løsning
> $\gcd(35,36) = 1$ → $35\in P_{36}$. $35\equiv -1$ → $35\cdot 35\equiv 1$ → $35^{-1} = 35$.

### Ø9.2 Minste undergruppe av $\mathbb Z/3\times\mathbb Z/6\times\mathbb Z/10$ som inneholder $(2,2,2)$ – og indeksen
> [!success]- Løsning
> $H = \langle(2,2,2)\rangle$, $|H| = \operatorname{lcm}(3, 3, 5) = 15$. $[G:H] = 180/15 = 12$. Se [[Direct product]].

### Ø9.3 Vis at $P_{55}$ ikke har elementer av orden 3
> [!success]- Løsning
> $|P_{55}| = 40$, $3\nmid 40$ → Lagrange: ingen element av orden 3.
