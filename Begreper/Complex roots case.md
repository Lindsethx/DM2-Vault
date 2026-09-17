---
aliases: [komplekse røtter, complex roots, komplekse konjugerte røtter]
tags: [begrep, tema/07]
---
# Complex roots case (komplekse røtter)

> [!abstract] Kort sagt
> Røtter $k e^{\pm i\theta}$ ⇒ $a_n = k^n\big(c_1\cos(n\theta) + c_2\sin(n\theta)\big)$

## Oppskrift
1. Løs $r^2 + Br + C = 0$ → $r = x \pm iy$.
2. Skriv på [[Polar form|polarform]]: $k = \sqrt{x^2+y^2}$, $\theta = \arg(x + iy)$.
3. Sett inn i formelen og bruk startverdiene.

> [!example] Øving 7: $a_n + 2a_{n-1} + 2a_{n-2} = 0$, $a_0=1$, $a_1=3$
> 1. $r = \frac{-2\pm\sqrt{4-8}}{2} = -1\pm i$
> 2. $k = \sqrt 2$. $-1+i$ ligger i 2. kvadrant på linja $y = -x$ → $\theta = 3\pi/4$
> 3. $a_n = (\sqrt2)^n\big(x\cos\tfrac{3n\pi}{4} + y\sin\tfrac{3n\pi}{4}\big)$
> 4. $n=0$: $x = 1$. $n=1$: $\sqrt2\left(-\tfrac{1}{\sqrt2} + y\tfrac{1}{\sqrt2}\right) = -1 + y = 3 \Rightarrow y = 4$
> 5. $a_n = (\sqrt2)^n\big(\cos\tfrac{3n\pi}{4} + 4\sin\tfrac{3n\pi}{4}\big)$

> [!tip] Periodisitet
> Er $k = 1$, er følgen periodisk hvis $\theta/(2\pi)$ er rasjonal. Med $\theta = \pi/6$: periode $2\pi/(\pi/6) = 12$ (eksamen 2022). Se [[Periodic sequence]].

> [!casio] Casio gir $k$ og $\theta$ direkte
> SHIFT MENU (SET UP) → Complex Mode: `r∠θ`, Angle: `Rad`. EQUA → POLY → 2 → `1, 2, 2` → SOLV → viser `1.414∠2.356`. Del 2.356 på π → 0.75 → $\theta = 3\pi/4$.

## Se også
[[Polar form]] · [[Oppskrift – Løse lineær rekurrens]]
