---
tags: [cheatsheet, tema/02]
---
# 2 · Cheatsheet – Induksjon og rekursjon

## Induksjonsmal
1. **Induction start:** $S(n_0)$
2. **Induction assumption:** $S(k)$
3. **Induction step:** $S(k)\Rightarrow S(k+1)$ – merk linja der antagelsen brukes

| Type | Base | Steg |
|---|---|---|
| Vanlig | $n_0$ | $k\to k+1$ |
| Sterk (2 steg tilbake) | $n_0$ **og** $n_0 + 1$ | alle $\le k$ → $k+1$ |
| Peano | $0$ | $k\to s(k)$ |
| Strenger | $\varepsilon$ | $t\to t\circ a$ |
| Regex | $\varepsilon$, $a$ | $r\mid s$, $rs$, $r^*$ |

## Rekursiv definisjon
Base + regel. $s_i = (2i+1)\bmod 4$: $s_0 = 1$, $s_{n+1} = 4 - s_n$.

## Velordning
Hver ikke-tom $A\subseteq\mathbb N$ har minste element.

## Tallbaser
- 10 → $b$: del på $b$, les rester nedenfra
- $b$ → 10: $\sum d_ib^i$
- $13_b = x\Rightarrow b = x - 3$

## Delelighet og rest
- $a\mid b\iff\exists n: an = b$
- $a = dq + r$, $0\le r< d$, $q = \lfloor a/d\rfloor$ (rund **ned**)

## GCD / LCM
- gcd: felles primtall, laveste potens · lcm: alle, høyeste potens
- $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = ab$
- Euklid: $\gcd(a,b) = \gcd(b, a\bmod b)$
- Bézout: $ax + by = \gcd(a,b)$; uendelig mange løsninger
- Utvidet Euklid: $\left[\begin{array}{cc|c}1&0&a\\0&1&b\end{array}\right]$, radoperasjoner

## Primtall
Test primtall $\le\sqrt n$.

## Casio
`GCD( )`, `LCM( )`, `Int÷`, `Rmdr`, RECUR-modus
