---
aliases: [parallell tilordning, sekvensiell tilordning, simultaneous assignment, swap, bytte verdier]
tags: [begrep, tema/05]
---
# Sequential vs parallel assignment

> [!abstract] Kort sagt
> - **Parallell** (spesifikasjon): `x,y := E1,E2` – begge uttrykk bruker **gamle** verdier.
> - **Sekvensiell** (kode): `x := E1; y := E2` – `E2` ser den **nye** `x`.

> [!example] Bytte verdier
> - Spes: `x,y := y,x` med $x=1, y=2$ → $x=2, y=1$
> - Kode: `x := y; y := x` → $x=2$, så $y = 2$ ✘

> [!example] Eksamen 2023
> Spes: `x,y := x',y' | x' = x-y ∧ y' = y-x`. Kode: `x := x-y; y := y-x`.
> Moteksempel $x = y = 1$: spes gir $(0, 0)$, kode gir $x=0$, deretter $y = 1 - 0 = 1$ → $(0,1)$ ✘
> **Fiks:** `VAR h := x; x := x-y; y := y-h` eller `x := x-y; y := -x`.

## Se også
[[Specification statement]] · [[Counterexample]]
