---
aliases: [lcm, minste felles multiplum, mfm, least common multiple]
tags: [begrep, tema/02]
---
# LCM – minste felles multiplum

> [!abstract] Kort sagt
> $\operatorname{lcm}(a,b)$ er det **minste** positive tallet som både $a$ og $b$ deler.

$$\operatorname{lcm}(a,b) = \frac{a\cdot b}{\gcd(a,b)}$$

## Via primfaktorisering
Ta **høyeste** potens av **hvert** primtall som finnes i minst ett av tallene.

> [!example] $\operatorname{lcm}(468, 663)$
> $\dfrac{468 \cdot 663}{39} = 7956$

## Bruksområder
- Snitt av mengder av multipler: $\{xn\}\cap\{yn\} = \{\operatorname{lcm}(x,y)\, n\}$ ([[Union and intersection]]).
- **Orden i direkte produkt:** orden av $(a,b)$ i $G\times H$ er $\operatorname{lcm}(\text{ord}(a), \text{ord}(b))$ ([[Direct product]]).
- Periode til en sum av periodiske følger.

> [!casio] Casio
> `LCM(468,663)` → 7956.

## Se også
[[GCD]] · [[Prime factorization]]
