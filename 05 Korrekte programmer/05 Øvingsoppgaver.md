---
tags: [øving, tema/05]
---
# 5 · Øvingsoppgaver – Korrekte programmer

[[05 Korrekte programmer|← Teori]] · [[05 Eksamensoppgaver|Eksamensoppgaver]] · [[05 Cheatsheet|Cheatsheet]]

## Oppvarming

### 5.1 Hoare-tripler (lett)
Gyldig eller ikke? a) $\{x = 3\}\ x := 2x\ \{x = 6\}$  b) $\{x > 0\}\ x := x - 1\ \{x > 0\}$  c) $\{x\ge 0\}\ x := x + 1\ \{x > 0\}$

> [!success]- Løsning
> a) ✔  b) ✘, moteksempel $x = 1$  c) ✔

### 5.2 LTL (lett)
Skriv som LTL: a) Systemet krasjer aldri. b) Hver forespørsel får til slutt svar. c) Lyset er grønt helt til knappen trykkes. d) Etter reset er telleren 0 i neste steg.

> [!success]- Løsning
> a) $G\,\neg\text{crash}$  b) $G(\text{req}\Rightarrow F\,\text{resp})$  c) $\text{green}\ U\ \text{button}$  d) $G(\text{reset}\Rightarrow X(\text{count} = 0))$

### 5.3 Rew (lett)
Anvend Rewrite: `{y = 5} x := x' | x' = y*y + 1`

> [!success]- Løsning
> `x := x' | x' = 5*5 + 1`

### 5.4 Fra (lett)
Anvend Contract frame: `a,b := a',b' | b' = a + b ∧ a' = a`

> [!success]- Løsning
> `b := b' | b' = a + b` (fjern $a$ fra rammen, bytt $a'$ med $a$ – ingen $a'$ igjen)

### 5.5 Str (middels)
Vis `{x > 0} y := y' | y' > x`  [=  `{x > 0} y := y' | y' = 2*x`

> [!tip]- Hint
> Bevisforpliktelse: $pre\land rel_2\Rightarrow rel_1$.

> [!success]- Løsning
> $x > 0\land y' = 2x\Rightarrow y' = x + x > x$ ✔. Deretter Ass: `y := 2*x`.

### 5.6 Korrekt eller ikke? (eksamen-stil)
Spes: `{x >= 10} y := y' | y' > x ∧ y' < 2*x`
a) `{x >= 0} y := y' | y' = x + 1`  b) `{x >= 20} y := y' | y' = x + 1`  c) `{x >= 0} y := y' | y' = 2*x`

> [!tip]- Hint
> Sjekk forkrav-retningen først, så hver del av relasjonen. Husk at rammen er bare `y`, så $x' = x$ er implisitt.

> [!success]- Løsning
> a) ✔ Wep ($x\ge10\Rightarrow x\ge0$). Str: $y' = x+1 > x$ ✔ og $x + 1 < 2x\iff x > 1$ ✔ når $x\ge 10$. (Men for kodens egen pre $x\ge 0$ feiler $x = 0$: $1 < 0$ ✘ – løsningsforslag-stilen ville kalt den ukorrekt. Nevn nyansen, se [[Oppskrift – Er koden korrekt (refinement)]].)
> b) ✘ Kodens forkrav er **sterkere**: for $x = 10$ gir koden ingen garanti.
> c) ✘ $y' = 2x\not< 2x$. Moteksempel $x = 10$: $y' = 20$.

### 5.7 Parallell vs sekvensiell (middels)
Spes: `x,y := x',y' | x' = x + y ∧ y' = x`. Kode: `x := x + y; y := x`. Korrekt?

> [!success]- Løsning
> ✘. Moteksempel $x = 1, y = 1$: spes gir $(2, 1)$. Koden gir $x = 2$, deretter $y = 2$ → $(2,2)$.
> Fiks: `VAR h := x; x := x + y; y := h`.

## Fra øving 5 (kursets oppgaver)

### Ø5.1 Er `and` korrekt?
```c
bool and(bool b1, bool b2) { return b1 ? b2 : false; }
```
> [!success]- Løsning
> Ja, mot spesifikasjonen `\result == b1 && b2`: $b_1$ = F → false = F ∧ $b_2$; $b_1$ = T → $b_2$ = T ∧ $b_2$. (Alle fire tilfeller dekket.)

### Ø5.2 Hvor mange tester for Fibonacci?
> [!success]- Løsning
> Uendelig mange i prinsippet – én per $n$. Testing kan ikke garantere korrekthet. Se [[Testing]].

### Ø5.3 «We can always reboot»
> [!success]- Løsning
> $G\,F\,\text{reboot}$. Se [[Oppskrift – Temporal logikk]].

### Ø5.4 Interface for komplekse tall
> [!success]- Løsning
> Type `Complex` med `create(re, im): Complex`, `add(Complex, Complex): Complex`, `abs(Complex): Real`. Se [[Abstract data type]].

### Ø5.5 Utvid JML-Peano med mult og fib
> [!success]- Løsning
> Se [[Oppskrift – JML-utvidelse]].

### Ø5.6 Implementer komplekse tall
> [!success]- Løsning
> ```java
> public class ComplexImpl implements Complex {
>     private final double re, im;
>     public ComplexImpl(double re, double im) { this.re = re; this.im = im; }
>     public Complex create(double re, double im) { return new ComplexImpl(re, im); }
>     public Complex add(Complex a, Complex b) {
>         ComplexImpl x = (ComplexImpl) a, y = (ComplexImpl) b;
>         return new ComplexImpl(x.re + y.re, x.im + y.im);
>     }
>     public double abs(Complex a) {
>         ComplexImpl x = (ComplexImpl) a;
>         return Math.sqrt(x.re * x.re + x.im * x.im);
>     }
> }
> ```

### Ø5.7 Fra
`x,y,z := x',y',z' | z'=x' ∧ x'=x ∧ y'=x`
> [!success]- Løsning
> `y,z := y',z' | z'=x ∧ y'=x`. Se [[Contract frame]].

### Ø5.8 Str: legg til $y' > 0$
`{x>0 ∧ y>0} x,y := x',y' | y' = x+y`
> [!success]- Løsning
> `[= {x>0 ∧ y>0} x,y := x',y' | y' = x+y ∧ y' > 0`. Bevisforpliktelse $pre\land(y'=x+y\land y'>0)\Rightarrow y' = x+y$ – conjunctive simplification.

### Ø5.9 Absoluttverdi ved refinement
`Abs(x,z:NUM) z := z' | z' = abs x`
> [!success]- Løsning
> InI med $G = x\ge0$, så Str + Ass i hver gren → `if x >= 0 then z := x else z := -x`. Full utledning i [[Introduce IF]].
