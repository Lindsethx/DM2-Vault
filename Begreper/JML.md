---
aliases: [Java Modeling Language, requires, ensures, "\\result", JML-spesifikasjon]
tags: [begrep, tema/05]
---
# JML (Java Modeling Language)

> [!abstract] Kort sagt
> Spesifikasjoner skrevet som kommentarer i Java: `//@ requires` = [[Precondition|forkrav]], `//@ ensures` = [[Postcondition|etterkrav]], `\result` = returverdien.

## Peano-interfacet fra kurset
```java
public interface Peano {
  //@ ensures \result != null
  public Peano zero();
  //@ requires p != null;
  //@ ensures \result != null && \result != zero()
  public Peano succ(Peano p);
  //@ requires p != null && p != zero();
  //@ ensures \result != null && succ(\result) == p
  public Peano pred(Peano p);
  //@ requires p1 != null && p2 != null;
  //@ ensures \result == (p2==zero()) ? p1 : succ(add(p1,pred(p2)))
  public Peano add(Peano p1, Peano p2);
}
```

## Oppskrift: fra rekursiv definisjon til JML
Rekursiv definisjon med tilfeller → **nøstet `?:`**.

| Matte | JML |
|---|---|
| $f(0) = \dots$ | `(p==zero()) ? … :` |
| $f(s(0)) = \dots$ | `(p==one()) ? … :` eller `(p==succ(zero())) ? … :` |
| $f(s(s(X))) = f(X)$ | `f(pred(pred(p)))` |
| $s(X)$ på høyresiden | `succ(…)` |

> [!example] Eksamen 2024: `mod2`
> ```java
> //@ requires p != null;
> //@ ensures \result == (p==zero()) ? zero()
> //@                  : (p==one())  ? one()
> //@                  : mod2(pred(pred(p)))
> public Peano mod2(Peano p);
> ```

> [!warning] Husk
> - `requires … != null` for alle argumenter.
> - Returtype kan være `bool` (eksamen 2021: `geq`).

## Se også
[[Oppskrift – JML-utvidelse]] · [[Peano arithmetic]] · [[Hoare triple]]
