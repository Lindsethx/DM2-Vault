---
aliases: [primtallsfaktorisering, primfaktorisering, prime representation, faktorisering]
tags: [begrep, tema/02]
---
# Prime factorization (primtallsfaktorisering)

> [!abstract] Kort sagt
> Hvert heltall $n > 1$ kan skrives **entydig** som et produkt av primtall: $n = p_1^{e_1} p_2^{e_2}\cdots$

## Metode – del med minste primtall
> [!example] $468$
> $468 = 2 \cdot 234 = 2\cdot 2 \cdot 117 = 2^2 \cdot 3 \cdot 39 = 2^2 \cdot 3^2 \cdot 13$

> [!example] $663$
> Tverrsum 15 → delelig med 3: $663 = 3 \cdot 221 = 3 \cdot 13 \cdot 17$

## Bruk
- **[[GCD]]**: laveste potens av felles primtall → $\gcd(468,663) = 3 \cdot 13 = 39$
- **[[LCM]]**: høyeste potens av alle primtall → $2^2\cdot 3^2 \cdot 13 \cdot 17 = 7956$
- **[[Euler's totient function|φ(n)]]**: $\varphi(n) = n \prod_{p\mid n}(1 - 1/p)$
- **Antall prime faktorer** (eksamen 2021 oppg. 12): tell med multiplisitet, $12 = 2\cdot2\cdot 3$ har 3.

> [!casio] Casio
> fx-9860GIII har ikke innebygd faktorisering i RUN-MAT, men `Rmdr` / `MOD` gjør prøvedivisjon rask. (Noen modeller har `FACT` – sjekk OPTN-menyene dine.)

## Se også
[[Prime number]] · [[GCD]] · [[LCM]]
