---
aliases: [abstrakt datatype, ADT, interface, grensesnitt, signatur]
tags: [begrep, tema/05]
---
# Abstract data type (ADT) / interface

> [!abstract] Kort sagt
> En datatype beskrevet **bare** ved operasjonene sine (navn, argumenttyper, returtype) – ikke ved hvordan den er implementert.

> [!example] Øving 5: komplekse tall
> ```java
> public interface Complex {
>     Complex create(double re, double im);
>     Complex add(Complex a, Complex b);
>     double abs(Complex a);
> }
> ```
> En implementasjon kan lagre $(re, im)$ eller $(r, \theta)$ – brukeren merker ingen forskjell.

## Med semantikk: [[JML]]
Et interface sier bare *typene*. Legger du til `requires`/`ensures`, sier du også *hva* operasjonene gjør.

## Se også
[[JML]] · [[Specification statement]]
