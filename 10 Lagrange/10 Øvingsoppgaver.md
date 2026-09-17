---
tags: [øving, tema/10]
---
# 10 · Øvingsoppgaver – Lagrange

[[10 Lagrange|← Teori]] · [[10 Eksamensoppgaver|Eksamensoppgaver]] · [[10 Cheatsheet|Cheatsheet]]

## Oppvarming

### 10.1 Mulige ordener (lett)
$|G| = 12$. Hvilke ordener kan en undergruppe ha? Kan et element ha orden 5?

> [!success]- Løsning
> 1, 2, 3, 4, 6, 12. Orden 5: nei, $5\nmid 12$.

### 10.2 Sideklasser (lett)
Finn sideklassene av $H = \{0, 3\}$ i $\mathbb Z/6$ og indeksen.

> [!success]- Løsning
> $\{0,3\}$, $\{1,4\}$, $\{2,5\}$. $[G:H] = 3$.

### 10.3 Primtallsorden (lett)
$|G| = 7$. Hvilke undergrupper finnes? Er $G$ syklisk?

> [!success]- Løsning
> Bare $\{e\}$ og $G$. Ja, syklisk – ethvert $g\ne e$ har orden 7.

### 10.4 Orden i $P_{13}$ (middels)
Finn ordenen til 3 i $P_{13}$ og sjekk mot Lagrange.

> [!success]- Løsning
> $3, 9, 27\equiv 1$ → orden 3. $3\mid 12$ ✔

### 10.5 Intervall (eksamen-stil)
$|P_{31}| = 30$. En undergruppe $H$ har $10 < |H| < 30$. Hva er $|H|$?

> [!success]- Løsning
> Divisorer av 30: 1, 2, 3, 5, 6, 10, 15, 30. I intervallet: **15**.

### 10.6 To undergrupper (middels)
$G$ har undergrupper av orden 4 og 6. Hva er minste mulige $|G|$?

> [!success]- Løsning
> $|G|$ delelig med $\operatorname{lcm}(4,6) = 12$. Minst 12 (f.eks. $\mathbb Z/12$ har begge).

### 10.7 Fermat-test (middels)
Vis at $91$ ikke er primtall med Fermat.

> [!success]- Løsning
> $2^{90}\bmod 91 = 64\ne 1$ → sammensatt. ($91 = 7\cdot 13$.)
> > [!casio] `MOD_Exp(2,90,91)`

## Fra øving 10 (kursets oppgaver)

### Ø10.1 $\varphi(126)$
> [!success]- Løsning
> 36. Se [[Euler's totient function]].

### Ø10.2 Fermat: 527 og 1105 er ikke primtall
> [!success]- Løsning
> $2^{526}\bmod 527 = 64\ne 1$. For 1105: $2^{1104}\equiv 1$ (Carmichael!), men $5^{1104}\bmod 1105 = 885\ne 1$. Se [[Fermat primality test]].
