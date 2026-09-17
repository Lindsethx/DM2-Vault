---
tags: [cheatsheet, tema/08]
---
# 8 · Cheatsheet – Gruppeteori

## Gruppe $(G,\cdot)$
1. Assosiativ 2. Nøytralt $e$ 3. Inverser (+ lukket)
- $e$ og inverser er entydige
- $(ab)^{-1} = b^{-1}a^{-1}$ · $(a^{-1})^{-1} = a$
- Kansellering: $ab = ac\Rightarrow b = c$

## Cayley-tabell
- $e$: rad = overskrift
- Gruppe ⇒ **latinsk kvadrat** (hvert element én gang per rad/kolonne)
- Abelsk ⟺ symmetrisk om diagonal
- Diagonal = $g^2$; $e$ på diagonal ⇒ orden ≤ 2

## Orden
- $|G|$ = antall elementer
- $|g|$ = minste $n > 0$ med $g^n = e$ = $|\langle g\rangle|$
- $\mathbb Z/n$: $|a| = n/\gcd(a,n)$
- $G\times H$: $|(a,b)| = \operatorname{lcm}(|a|,|b|)$
- $|g|$ deler $|G|$ (Lagrange)

## Undergruppe $H\subseteq G$
Inneholder $e$ · lukket under $\cdot$ · lukket under inverser (endelig: holder med lukket)

## Syklisk
$G = \langle g\rangle$ ⟺ finnes $g$ med $|g| = |G|$
- syklisk ⇒ abelsk
- $\mathbb Z/n$: generatorer $k$ med $\gcd(k,n) = 1$
- $\mathbb Z/m\times\mathbb Z/n$ syklisk ⟺ $\gcd(m,n) = 1$
- primtallsorden ⇒ syklisk

## Grupper

| | $\lvert G\rvert$ | abelsk | syklisk |
|---|---|---|---|
| $\mathbb Z/n$ | $n$ | ✔ | ✔ |
| $P_n$ | $\varphi(n)$ | ✔ | varierer |
| $D_n$ | $2n$ | ✘ ($n\ge3$) | ✘ |
| $S_n$ | $n!$ | ✘ ($n\ge3$) | ✘ |

## $D_4$
$e, r, r^2, r^3$ (rotasjoner), $s, rs, r^2s, r^3s$ (speilinger) · $r^4 = s^2 = e$ · $sr = r^{-1}s$
