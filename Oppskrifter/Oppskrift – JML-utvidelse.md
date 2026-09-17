---
tags: [oppskrift, tema/05]
---
# Oppskrift – Utvid JML-interfacet

**Brukes på:** eksamen 2021 og 2024 oppg. 5, øving 5. Se [[JML]].

## Steg
1. **Skriv den matematiske definisjonen** som tilfeller (ofte gitt).
2. **`requires`:** alle argumenter `!= null` (og evt. `!= zero()` hvis funksjonen ikke gir mening for 0).
3. **`ensures`:** `\result == ` + nøstet `?:`, ett tilfelle per linje:

   | Matte | JML |
   |---|---|
   | $X = 0$ | `p==zero()` |
   | $X = 1$ | `p==one()` eller `p==succ(zero())` |
   | $s(X)$ som argument | `pred(p)` for å få $X$ |
   | $s(\dots)$ i resultatet | `succ(…)` |
   | $a + b$ | `add(a, b)` |

4. **Signatur:** `public Peano navn(Peano p1, Peano p2);` (eller `bool`).

> [!example] Øving 5: multiplikasjon (fra ·.1 og ·.2)
> $0\cdot a = 0$, $s(x)\cdot a = x\cdot a + a$
> ```java
> //@ requires p1 != null && p2 != null;
> //@ ensures \result == (p1==zero()) ? zero()
> //@                  : add(mult(pred(p1), p2), p2)
> public Peano mult(Peano p1, Peano p2);
> ```

> [!example] Øving 5: Fibonacci
> $fib(0) = 0$, $fib(1) = 1$, $fib(s(s(X))) = fib(s(X)) + fib(X)$
> ```java
> //@ requires p != null;
> //@ ensures \result == (p==zero()) ? zero()
> //@                  : (p==succ(zero())) ? succ(zero())
> //@                  : add(fib(pred(p)), fib(pred(pred(p))))
> public Peano fib(Peano p);
> ```
