---
tags: [casio, verktøy]
aliases: [Casio, Kalkulator, fx-9860GIII, Casio fx-9860GIII]
---
# Casio fx-9860GIII – guide for DM2

[[00 Hjem|← Hjem]]

> [!warning] Les dette først
> - Tastesekvenser kan variere litt mellom OS-versjoner. Der jeg ikke er sikker, står det **(test)**. Det du selv har bekreftet (RECUR) står med **✔**.
> - Sjekk hvilke hjelpemidler som er tillatt på **eksamen**. På eksamen må utregningen stå på arket – bruk kalkulatoren til å **sjekke**.
> - Menynavn: **RUN-MAT** (regning), **STAT** (lister), **TABLE**, **RECUR**, **EQUA** (ligninger), **PRGM** (programmer). Velg dem fra MENU.
> - `SET UP` = **SHIFT MENU**. `List` = **SHIFT 1**. `Ans` = **SHIFT (-)**. `i` = **SHIFT 0**.

## Hurtigoversikt

| Oppgavetype | Verktøy | Tema |
|---|---|---|
| GCD, LCM | `GCD( )`, `LCM( )` | [[02 Induksjon og rekursjon\|2]], [[09 Pn og modulær aritmetikk\|9]] |
| Kvotient og rest | `Int÷`, `Rmdr` | 1, 2 |
| $a^k\bmod n$, invers, Fermat | `MOD_Exp( )` | 9, 10 |
| Rekursiv følge | RECUR | 2, 7 |
| Sannhetstabell | STAT-lister | 1 |
| Tallbaser | SET UP → Mode | 2 |
| Karakteristisk ligning | EQUA → POLY | 7 |
| Konstanter $c_1, c_2$ | EQUA → SIML | 7 |
| Polarform $k, \theta$ | Complex Mode `r∠θ` | 7 |
| Relasjonsmatriser | matriser, `Trn` | 6 |
| Alle kodeord / syndrom | matriseprodukt | 11, 12 |
| Binomisk sannsynlighet | STAT → DIST → BINOMIAL | 11 |
| Orden av element | `MOD(Ans×a,n)` gjentatt | 8, 9 |
| Divisorer av $n$ | TABLE med `MOD(n,X)` | 10 |

---

## GCD, LCM og rest
**Brukes i:** [[GCD]], [[LCM]], [[Division algorithm]], [[Union and intersection]]

**GCD / LCM** (RUN-MAT)
1. OPTN → NUM (evt. F6 ▷ for å bla).
2. Velg `GCD` eller `LCM`.
3. Skriv `GCD(468,663)` → EXE → **39**.

**Kvotient og rest** (RUN-MAT)
1. OPTN → CALC → `Int÷` (kvotient) og `Rmdr` (rest).
2. `3201 Int÷ 154` → **20**. `3201 Rmdr 154` → **121**.

> [!warning] Negative tall (test)
> Prøv `-2453 Int÷ 185` og `-2453 Rmdr 185`. Matematisk riktig: $q = -14$, $r = 137$. Får du $-13$ og $-48$, runder kalkulatoren mot null → juster: $q - 1$, $r + 185$. Prøv også `MOD(-2453,185)`.

**Euklid steg for steg:** `663 Rmdr 468` → 195, `468 Rmdr 195` → 78, `195 Rmdr 78` → 39, `78 Rmdr 39` → 0 ⇒ gcd = 39.

---

## Sannhetstabeller med lister
**Brukes i:** [[Truth table]], [[Oppskrift – Sannhetstabell]]

**Idé:** T = 1, F = 0. Logiske operatorer blir vanlig regning, og en liste-formel regner hele kolonnen.

| Logikk | Regning |
|---|---|
| $\neg p$ | `1-p` |
| $p\land q$ | `p×q` |
| $p\lor q$ | `p+q-p×q` |
| $p\oplus q$ | `(p-q)²` |
| $p\Rightarrow q$ | `1-p+p×q` |
| $p\Leftrightarrow q$ | `1-(p-q)²` |

**Steg**
1. MENU → STAT.
2. Fyll inn (samme rekkefølge som løsningsforslagene):
   - List 1 ($p$): `0,1,0,1,0,1,0,1`
   - List 2 ($q$): `0,0,1,1,0,0,1,1`
   - List 3 ($r$): `0,0,0,0,1,1,1,1`
3. Flytt markøren opp til **overskriften** på List 4 (cellen med «List 4»-navnet / SUB-raden, avhengig av OS – **test**), skriv formelen, EXE. Eksempel $P_1 = \neg p\lor\neg q$:
   `(1-List 1)+(1-List 2)-(1-List 1)(1-List 2)`
4. Fortsett med List 5, 6, … for neste deluttrykk (du kan bruke List 4 i formelen).
5. Siste kolonne bare 1-ere → tautologi.

> [!tip] Alternativ med logiske operatorer (test)
> RUN-MAT: OPTN → (F6 ▷) → LOGIC gir `And`, `Or`, `Not`, `Xor`. Prøv `Not List 1 Or List 2` – fungerer det på lister, er det enda raskere.

---

## RECUR – rekursive følger
**Brukes i:** [[Recursive definition]], [[Recurrence relation]], [[Periodic sequence]]

**Steg ✔** (bekreftet av deg)
1. MENU → RECUR.
2. Stå på linja `an+2:` (velg evt. type med F3 TYPE).
3. Skriv formelen med F-tastene: `an+1` og `an` finnes blant F-tastene (de bytter etter hvor mye du har skrevet). Eks. $a_{n+2} = a_{n+1} + a_n - 5$: **F3** (an+1) `+` **F2** (an) `-5` EXE.
4. Sett startverdier og rekkevidde i SET/RANG (F5): Start, End, $a_0$, $a_1$.
5. TABL (F6) → tabell over $n$ og $a_n$.

> [!example] Sjekk en lukket form
> Løs rekurrensen for hånd. Legg formelen inn i TABLE som $Y_1$ (med X for n). Sammenlign med RECUR-tabellen for $n = 0..6$. Samme tall → riktig.

---

## Tallbaser
**Brukes i:** [[Number base]], [[Oppskrift – Tallbaser]]

**Base 2, 8, 16**
1. RUN-MAT → SHIFT MENU (SET UP) → **Mode** → velg `Oct` (eller `Bin`/`Hex`).
2. Skriv tallet med desimal-prefiks `d` (fra F-tastmenyen for prefikser, **test**): `d123` EXE → **173**.
3. Sett Mode tilbake til `Dec` (eller Comp) etterpå!

**Andre baser (f.eks. 15):** gjentatt `Int÷` og `Rmdr`:
- `123 Int÷ 15` → 8, `123 Rmdr 15` → 3
- `8 Int÷ 15` → 0, `8 Rmdr 15` → 8
- Les nedenfra: **83**

---

## Matriser
**Brukes i:** [[Relation matrix]], [[Boolean matrix product]], [[Transpose]], [[Dihedral group]]

**Legge inn**
1. RUN-MAT → **SHIFT 2** (MAT/VCT) – på noen OS-versjoner F1 (MAT) **(test)**.
2. Velg `Mat A` → EXE → skriv dimensjon (rader EXE, kolonner EXE).
3. Fyll inn verdier. EXIT.

**Regne** (RUN-MAT)
- Hent matrise: OPTN → MAT → `Mat`, deretter ALPHA + bokstav (f.eks. `Mat A`).
- Produkt: `Mat A × Mat B` EXE.
- Transponert: OPTN → MAT → `Trn` → `Trn Mat A`.
- Resultatet ligger i `Mat Ans`. Lagre: `Mat Ans → Mat C` (→-tasten).

**Relasjoner**

| Egenskap | Regn | Sjekk |
|---|---|---|
| Symmetrisk | `Mat A - Trn Mat A` | nullmatrise? |
| Transitiv | `Mat A × Mat A` | tall > 0 bare der Mat A har 1? |
| Antisymmetrisk | se på Mat A og `Trn Mat A` | ingen felles 1 utenfor diagonalen |

**$D_4$:** legg inn $r = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ som Mat R og $s = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ som Mat S. Regn produkter og sammenlign – f.eks. `Mat R × Mat S` vs `Mat S × Mat R`.

---

## Rekurrensrelasjoner
**Brukes i:** [[Oppskrift – Løse lineær rekurrens]], [[Complex roots case]], [[Polar form]]

**1. Røtter av karakteristisk ligning**
1. MENU → EQUA → **F2** (POLY) → **F1** (grad 2).
2. Skriv $a$, $b$, $c$ fra $ar^2 + br + c = 0$, EXE etter hver.
3. **F1** (SOLV).

**Komplekse røtter på polarform**
1. I EQUA: SHIFT MENU (SET UP) → **Complex Mode** → `r∠θ`. **Angle** → `Rad`.
2. Løs som over. $r^2 + 2r + 2 = 0$ gir `1.414∠2.356`.
3. $k = 1.414 = \sqrt2$. $\theta$: regn `2.356÷π` i RUN-MAT → `0.75` → $\theta = 3\pi/4$.
4. Viser den «No Real Roots» e.l.: sjekk at Complex Mode ikke står på Real.

**2. Konstanter fra startverdier**
1. EQUA → **F1** (SIML) → 2 ukjente.
2. Hver rad: koeffisient for $c_1$, koeffisient for $c_2$, høyreside.
   - $n = 0$: $1\cdot c_1 + 1\cdot c_2 = a_0$
   - $n = 1$: $r_1 c_1 + r_2 c_2 = a_1$
   - Dobbelrot, formen $(c_1 + c_2n)r^n$: radene blir $1\cdot c_1 + 0\cdot c_2 = a_0$ og $r\cdot c_1 + r\cdot c_2 = a_1$
3. SOLV.

**3. Kontroll** – se [[#RECUR – rekursive følger]].

---

## Modulær regning
**Brukes i:** [[Modular exponentiation]], [[Modular inverse]], [[Fermat primality test]], [[Order of an element]], [[RSA]]

**Rest:** OPTN → NUM → `MOD(a,n)`. Eks. `MOD(2257^3,5)` → 3.

**Store potenser:** OPTN → NUM → (▷) → `MOD_Exp(a,k,n)` = $a^k\bmod n$ **(test at den finnes på din OS-versjon)**.
- `MOD_Exp(2,526,527)` → 64 → 527 er ikke primtall
- `MOD_Exp(8,27,55)` → 2 (RSA-dekryptering)

**Invers mod $n$** (når $\gcd(a,n) = 1$)
- $n$ primtall: `MOD_Exp(a, n-2, n)`
- ellers: `MOD_Exp(a, φ(n)-1, n)`
- sjekk alltid: `MOD(a×svar, n)` → 1

**Orden til $a$ i $P_n$** (eller potenser generelt)
1. RUN-MAT: skriv `a` EXE.
2. Skriv `MOD(Ans×a,n)` EXE.
3. Trykk EXE igjen og igjen – hvert trykk er neste potens. Tell trykk til du ser **1**.
   (Additivt i $\mathbb Z/n$: `MOD(Ans+a,n)` og se etter 0.)

**Uten MOD_Exp** – gjentatt kvadrering: `2` EXE, så `MOD(Ans²,527)` EXE gjentatt gir $2^2, 2^4, 2^8, \dots$ Noter de du trenger og gang sammen mod 527.

**Divisorer av $n$** (til Lagrange): MENU → TABLE → $Y_1$ = `MOD(210,X)`, SET: Start 1, End 210, Step 1 → radene med 0 er divisorene.

---

## Kodeteori
**Brukes i:** [[Oppskrift – Kodeord og d_min]], [[Syndrome]], [[Error probability]]

**Alle kodeord på én gang**
1. Mat A = alle ikke-null meldinger som rader.
   - $k = 3$ (7×3): `001, 010, 011, 100, 101, 110, 111`
   - $k = 4$ (15×4): `0001` … `1111`
   - Lag dem én gang og la dem ligge i Mat A / Mat B!
2. Mat G = generatormatrisen (bruk en ledig bokstav).
3. `Mat A × Mat G` → hver rad er et kodeord **før mod 2**.
4. Les: partall → 0, oddetall → 1. **Vekt** = antall oddetall i raden.
5. $d_{min}$ = minste vekt.

**Syndrom**
1. Mat H = paritetssjekkmatrisen.
2. Mat R = $r$ som **kolonne** ($n\times 1$).
3. `Mat H × Mat R` → les mod 2.
4. Tips: `Trn` gjør en rad til en kolonne.

**Binomisk sannsynlighet**
- MENU → STAT → F5 (DIST) → F5 (BINOMIAL) → F1 (Bpd): x = antall feil, Numtrial = $n$, p = bitfeil → EXE.
- Eller RUN-MAT: `6C2×0.001²×0.999^4` (nCr: OPTN → PROB).

---

## Programmer (valgfritt)
MENU → PRGM → NEW → skriv navn → skriv koden. `?` og `→` finner du i PRGM-menyene (SHIFT VARS). Kjør med EXE på programnavnet. **(test)**

**$\varphi(n)$**
```
"N"?→N
0→C
For 1→K To N
If GCD(K,N)=1
Then C+1→C
IfEnd
Next
C
```

**Orden av $a$ i $P_n$**
```
"A"?→A
"N"?→N
MOD(A,N)→P
1→K
While P≠1
MOD(P×A,N)→P
K+1→K
WhileEnd
K
```
(Forutsetter $\gcd(a,n) = 1$, ellers går den i evig løkke.)
