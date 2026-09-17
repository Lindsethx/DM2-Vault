---
tags: [eksamen, tema/05]
---
# 5 · Eksamensoppgaver – Korrekte programmer

[[05 Korrekte programmer|← Teori]] · [[05 Øvingsoppgaver|Øvingsoppgaver]] · [[05 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 5: fire kodebiter
Spes: `{x >= 30} x,y := x',y' | y' >= 0 and y' < x and 0 = (x-y') mod 3`
(a) `{x>=0} y:=y'|y'=x-3` (b) `{x>=3} y:=y'|y'=x-3` (c) `{x>=0} y:=y'|y'=x mod 3` (d) `{x>=3} y:=y'|y'=x mod 3`

**Metode:** [[Oppskrift – Er koden korrekt (refinement)]]

> [!tip]- Hint
> Alle fire endrer bare $y$ → trenger Str + Fra for $x' = x$. Sjekk så $pre_K$ mot $pre_S$ og relasjonen for små $x$ innenfor $pre_K$.

> [!success]- Løsning
> Felles: implisitt $x' = x$ → Str og Fra.
> (a) ✘ $x = 2$: $y' = -1$ bryter $y'\ge 0$.
> (b) ✔ Wep; Str: $y' = x - 3 < x$, $x - y' = 3$, og $x\ge3\Rightarrow y'\ge 0$.
> (c) ✘ $x = 2$: $y' = 2\not< 2$.
> (d) ✔ Wep; Str: $0\le y' < 3\le x$ og $x - y'\equiv 0\pmod 3$.

## 2024 – Oppgave 5: JML `mod2`
$mod2(0) = 0$, $mod2(s(0)) = s(0)$, $mod2(s(s(X))) = mod2(X)$

> [!success]- Løsning
> ```java
> //@ requires p != null;
> //@ ensures \result == (p==zero()) ? zero()
> //@                  : (p==one())  ? one()
> //@                  : mod2(pred(pred(p)))
> public Peano mod2(Peano p);
> ```

## 2023 – Oppgave 5: parallell vs sekvensiell
Spes: `x,y := x',y' | x' = x-y ∧ y' = y-x`. Kode: `x := x-y; y := y-x;`

> [!success]- Løsning
> Ikke korrekt: koden bruker ny $x$ i linje 2. Moteksempel $x = y = 1$: spes $(0,0)$, kode $(0,1)$. (Koden virker når $x = 0$.)
> Fiks: `VAR h := x; x := x-y; y := y-h;` eller `x := x-y; y := -x;`

## 2022 – Oppgave 5: bevis med refinement
Vis at `{x=0} x:=x+3` implementerer `{x=0} x:=x' | x'^3 - 3x'^2 + 3x' - 9 = 0`.

> [!tip]- Hint
> Str med $rel_2 = (x' = x + 3)$, så Ass.

> [!success]- Løsning
> Str: bevis $x = 0\land x' = x+3\Rightarrow x'^3 - 3x'^2 + 3x' - 9 = 0$. Med $x' = 3$: $27 - 27 + 9 - 9 = 0$ ✔.
> Ass: `{x=0} x:=x' | x'=x+3  [=  {x=0} x:=x+3`.

## 2021 – Oppgave 9: JML `geq`
$(X\ge 0) = true$, $(0\ge s(X)) = false$, $(s(X)\ge s(Y)) = (X\ge Y)$

> [!success]- Løsning
> ```java
> //@ requires p1 != null && p2 != null;
> //@ ensures \result == (p2==zero()) ? true
> //@                  : (p1==zero()) ? false
> //@                  : geq(pred(p1), pred(p2))
> public bool geq(Peano p1, Peano p2);
> ```

## 2021 – Oppgave 10: Rew
`{ x=12 } a := a' | a' = a + 2*x`
> [!success]- Løsning
> `a := a' | a' = a + 2*12`
