---
aliases: [Pn, P_n, multiplikativ gruppe mod n, enhetsgruppe, "(Z/n)*", group of units, P36, P55]
tags: [begrep, tema/09]
---
# Multiplicative group $P_n$

> [!abstract] Kort sagt
> $$P_n = \{k : 1\le k< n,\ \gcd(k,n) = 1\}$$ med **multiplikasjon mod $n$**. Orden $|P_n| = \varphi(n)$.

## Hvorfor bare de [[Coprime|innbyrdes primiske]]?
Bare de har en [[Modular inverse|invers]] mod $n$. F.eks. mod 8 har 2 ingen invers: $2k$ er alltid partall, aldri $\equiv 1$.

> [!example] Eksempler
> - $P_5 = \{1,2,3,4\}$, orden 4, syklisk
> - $P_8 = \{1,3,5,7\}$, orden 4, ikke syklisk
> - $P_{10} = \{1,3,7,9\}$, orden 4, syklisk (generator 3: $3, 9, 7, 1$)
> - $P_p$ for primtall $p$: $\{1,\dots,p-1\}$, orden $p-1$

> [!example] Øving 9: $35\in P_{36}$?
> $\gcd(35,36) = 1$ ✔. Invers: $35\equiv -1$, og $(-1)(-1) = 1$, så $35^{-1} = 35$.

> [!example] Eksamen 2025: sannsynlighet for $x\in P_{pq}$
> $\dfrac{\varphi(pq)}{pq} = \dfrac{(p-1)(q-1)}{pq} = \left(1-\tfrac1p\right)\left(1-\tfrac1q\right)\to 1$ når $p,q\to\infty$.
> (Dette er grunnen til at [[RSA]] fungerer med tilfeldige meldinger.)

## Se også
[[Euler's totient function]] · [[Modular inverse]] · [[09 Pn og modulær aritmetikk]]
