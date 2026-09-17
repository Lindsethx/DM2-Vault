---
aliases: [Bézout, Bezout, Bézouts identitet, Bezouts identitet, Bezout's identity]
tags: [begrep, tema/02]
---
# Bézout's identity (Bézouts identitet)

> [!abstract] Kort sagt
> For heltall $a, b$ finnes heltall $x, y$ med
> $$ax + by = \gcd(a,b)$$

## Konsekvenser
- Ligningen $ax + by = c$ har heltallsløsning **hvis og bare hvis** $\gcd(a,b) \mid c$.
- Har den én løsning $(x,y)$, har den **uendelig mange**: $\left(x + k\frac{b}{g},\ y - k\frac{a}{g}\right)$, $g = \gcd(a,b)$.
- Hvis $\gcd(a,n) = 1$: $ax + ny = 1 \Rightarrow ax \equiv 1 \pmod n$, altså er $x$ [[Modular inverse|inversen]] til $a$.

> [!example] Eksamen 2023 oppg. 9
> $28x + 32y = 4$. Utvidet Euklid gir $(-1, 1)$ og $(7, -6)$. Hvor mange løsninger? **Uendelig mange**: $(x + 32k,\ y - 28k)$ fungerer for alle $k$ (eller den minimale $(x + 8k, y - 7k)$).

## Se også
[[Extended Euclidean algorithm]] · [[GCD]]
