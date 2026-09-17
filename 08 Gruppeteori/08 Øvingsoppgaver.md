---
tags: [øving, tema/08]
---
# 8 · Øvingsoppgaver – Gruppeteori

[[08 Gruppeteori|← Teori]] · [[08 Eksamensoppgaver|Eksamensoppgaver]] · [[08 Cheatsheet|Cheatsheet]]

## Oppvarming

### 8.1 Gruppe eller ikke? (lett)
a) $(\mathbb Z, +)$  b) $(\mathbb N, +)$  c) $(\mathbb Z, -)$  d) $(\{1,-1\}, \cdot)$  e) $(\mathbb Z/5\setminus\{0\}, \cdot \bmod 5)$

> [!success]- Løsning
> a) ✔ b) ✘ ingen inverser c) ✘ ikke assosiativ d) ✔ e) ✔ (det er $P_5$)

### 8.2 Tabell for $\mathbb Z/4$ (lett)
Lag tabellen og finn ordenen til hvert element. Generatorer?

> [!success]- Løsning
> Tabell i [[Integers modulo n]]. $|0| = 1$, $|1| = 4$, $|2| = 2$, $|3| = 4$. Generatorer: 1 og 3.

### 8.3 Syklisk undergruppe (lett)
Finn $\langle 4\rangle$ i $\mathbb Z/6$ og $\langle 2\rangle$ i $P_7$.

> [!success]- Løsning
> $\langle4\rangle = \{4, 2, 0\}$. $\langle 2\rangle$ i $P_7$: $2, 4, 8\equiv 1$ → $\{1, 2, 4\}$.

### 8.4 Undergruppe? (lett)
I $\mathbb Z/6$: a) $\{0, 3\}$  b) $\{0, 1\}$  c) $\{0, 2, 4\}$  d) $\{1, 3, 5\}$

> [!success]- Løsning
> a) ✔ b) ✘ $1+1 = 2$ c) ✔ d) ✘ mangler $0$

### 8.5 Er tabellen en gruppe? (middels)

| · | a | b | c |
|---|---|---|---|
| a | a | b | c |
| b | b | a | a |
| c | c | c | b |

> [!tip]- Hint
> Latinsk kvadrat?

> [!success]- Løsning
> Rad $b$ inneholder $a$ to ganger (og ingen $c$) → **ikke** en gruppe.

### 8.6 Gruppealgebra (middels)
Forenkle: a) $(ab)^{-1}a$  b) $a(ba)^{-1}b$  c) $(a^{-1}b^{-1})^{-1}$

> [!success]- Løsning
> a) $b^{-1}a^{-1}a = b^{-1}$  b) $a\,a^{-1}b^{-1}\,b = e$  c) $ba$

### 8.7 Direkte produkt (middels)
Er $\mathbb Z/2\times\mathbb Z/2$ syklisk? Er $\mathbb Z/2\times\mathbb Z/5$?

> [!success]- Løsning
> $\mathbb Z/2\times\mathbb Z/2$: alle elementer har orden ≤ 2 < 4 → ✘.
> $\mathbb Z/2\times\mathbb Z/5$: $(1,1)$ har orden $\operatorname{lcm}(2,5) = 10$ → ✔.

## Fra øving 8 (kursets oppgaver – $D_4$)

> [!info] Merk
> Oppgavearket skriver $Q_4$ i oppgave 2–6, men mener gruppa $D_4$.

### Ø8.1 Nøytralt element i $D_4$
> [!success]- Løsning
> Identitetsavbildningen $id(x,y) = (x,y)$.

### Ø8.2 Speilingen $s$ i $y = x$ har orden 2
> [!success]- Løsning
> $s(x,y) = (y,x)$. $s\ne id$, og $s(s(x,y)) = s(y,x) = (x,y)$ → $s^2 = id$ → orden 2.

### Ø8.3 $D_4$ er ikke abelsk
> [!success]- Løsning
> $r$ = rotasjon 90°. $r\cdot s$ sender $(1,0)\mapsto(-1,0)$, men $s\cdot r$ sender $(1,0)\mapsto(1,0)$. Se [[Abelian group]].

### Ø8.4 Orden av $D_4$
> [!success]- Løsning
> 8 (4 rotasjoner + 4 speilinger).

### Ø8.5 Multiplikasjonstabell
> [!tip]- Hint
> Bruk matriser: $r = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $s = \begin{pmatrix}0&1\\1&0\end{pmatrix}$. Alle elementer: $e, r, r^2, r^3, s, rs, r^2s, r^3s$. Regel: $sr = r^3s$ (dvs. $sr^k = r^{-k}s$).

> [!success]- Løsning
> Rad $\cdot$ kolonne (rad-elementet utføres **etter** kolonne-elementet):
>
> | · | e | r | r² | r³ | s | rs | r²s | r³s |
> |---|---|---|---|---|---|---|---|---|
> | **e** | e | r | r² | r³ | s | rs | r²s | r³s |
> | **r** | r | r² | r³ | e | rs | r²s | r³s | s |
> | **r²** | r² | r³ | e | r | r²s | r³s | s | rs |
> | **r³** | r³ | e | r | r² | r³s | s | rs | r²s |
> | **s** | s | r³s | r²s | rs | e | r³ | r² | r |
> | **rs** | rs | s | r³s | r²s | r | e | r³ | r² |
> | **r²s** | r²s | rs | s | r³s | r² | r | e | r³ |
> | **r³s** | r³s | r²s | rs | s | r³ | r² | r | e |

### Ø8.6 Ekte undergruppe – abelsk?
> [!success]- Løsning
> $\{e, r, r^2, r^3\}$ – syklisk, derfor abelsk. (Også $\{e, s\}$, $\{e, r^2\}$, $\{e, r^2, s, r^2s\}$.)
