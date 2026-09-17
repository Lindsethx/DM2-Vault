---
tags: [oppskrift, tema/07]
---
# Oppskrift – Finn rekurrensen når løsningen er gitt

**Brukes på:** eksamen 2025 oppg. 7. Se [[Characteristic equation]].

## Steg
1. Les av røttene: $c_n = A\,r_1^n + B\,r_2^n$ → $r_1, r_2$.
2. Karakteristisk ligning: $(x - r_1)(x - r_2) = x^2 - (r_1+r_2)x + r_1r_2$.
3. Regn $S = r_1 + r_2$ og $P = r_1r_2$.
4. Rekurrens: $c_n - S\,c_{n-1} + P\,c_{n-2} = 0$.
5. **Sjekk** med $c_0, c_1, c_2$.

> [!example] $c_n = 2^n + 5^n$
> $S = 7$, $P = 10$ → $c_n - 7c_{n-1} + 10c_{n-2} = 0$.
> Sjekk: $c_0 = 2$, $c_1 = 7$, $c_2 = 29$. $29 - 49 + 20 = 0$ ✔

> [!tip] Konjugerte røtter
> $(a+\sqrt b)$ og $(a-\sqrt b)$: $S = 2a$, $P = a^2 - b$. Røttene forsvinner, koeffisientene blir heltall.
