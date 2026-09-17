---
aliases: [modulær invers, invers mod n, multiplikativ invers, inverse mod n, modular inverse]
tags: [begrep, tema/09]
---
# Modular inverse ($a^{-1}\bmod n$)

> [!abstract] Kort sagt
> $x$ med $a\cdot x\equiv 1\pmod n$. Finnes ⟺ $\gcd(a,n) = 1$, og er da **entydig** i $\{1,\dots,n-1\}$.

## Metode 1: utvidet Euklid (vis dette på eksamen)
Finn $x,y$ med $ax + ny = 1$. Da er $ax\equiv 1$, så $x\bmod n$ er inversen.

> [!example] Eksamen 2021: $28x\equiv 1\pmod{211}$
> Utvidet Euklid gir $98\cdot 28 - 13\cdot 211 = 1$ → $x = 98$.

## Metode 2: små tall – prøv
$7^{-1}\bmod 26$: $7\cdot 15 = 105 = 4\cdot 26 + 1$ → $15$.

## Metode 3: Euler (sjekk med kalkulator)
$a^{-1}\equiv a^{\varphi(n)-1}\pmod n$. For primtall $p$: $a^{-1}\equiv a^{p-2}$.

> [!casio] Casio-sjekk
> `MOD_Exp(28, 209, 211)` → 98 (fordi 211 er primtall, $\varphi = 210$, $210 - 1 = 209$).
> Eller bekreft: `MOD(28×98, 211)` → 1.

## Hvorfor entydig? (eksamen 2021 oppg. 17)
Inversen er gruppeinversen i $P_n$, og inverser i en gruppe er entydige.

## Se også
[[Extended Euclidean algorithm]] · [[Oppskrift – Invers i Pn]] · [[RSA]]
