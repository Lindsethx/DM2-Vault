---
tags: [oppskrift, tema/03]
---
# Oppskrift – EBNF → 4-tuppel

**Brukes på:** eksamen 2021 oppg. 3, øving 3, quiz 1. Se [[EBNF]] og [[Grammar]].

## Steg
1. **Finn EBNF-operatorene** `{ }`, `{ }+`, `[ ]`, `( )` i hver regel.
2. **Erstatt hver med en ny ikke-terminal** $X_1, X_2, \dots$:

   | EBNF | Nye regler |
   |---|---|
   | `{ Y }` | $X\to\varepsilon$, $X\to X\,Y$ |
   | `{ Y }+` | $X\to Y$, $X\to X\,Y$ |
   | `[ Y ]` | $X\to\varepsilon$, $X\to Y$ |
   | `( Y \| Z )` | $X\to Y$, $X\to Z$ |

3. **Del opp alternativer** `|` til separate regler.
4. **Skriv tuppelen:**
   - $T$ = alle terminaler (i apostrof / små bokstaver)
   - $NT$ = alle venstresider **inkl. de nye** $X_i$
   - $s$ = første regels venstreside
   - $R$ = alle regler som par. $\varepsilon$ skrives som tom høyreside `(X, )` eller `["X", []]`.

> [!example] Quiz-stil
> ```
> Cod → pen { Hog bed }+ | inn Ape
> Ape → Cod box Hog
> Hog → cup { Cod } | gym | Ape
> ```
> - `{Hog bed}+` → $X_1\to\text{Hog bed}\mid X_1\ \text{Hog bed}$
> - `{Cod}` → $X_2\to\varepsilon\mid X_2\ \text{Cod}$
>
> $T = \{\text{pen, bed, inn, box, cup, gym}\}$, $NT = \{\text{Cod, Ape, Hog}, X_1, X_2\}$, $s = \text{Cod}$
> $R$ = { (Cod, pen X1), (Cod, inn Ape), (Ape, Cod box Hog), (Hog, cup X2), (Hog, gym), (Hog, Ape), (X1, Hog bed), (X1, X1 Hog bed), (X2, ), (X2, X2 Cod) }

## Baklengs: 4-tuppel → EBNF
Samle regler med samme venstreside med `|`. Mønstre som $X\to\varepsilon\mid X\,Y$ kan skrives tilbake som `{ Y }`.
