---
aliases: [dihedral gruppe, diedergruppe, D4, D_n, symmetrigruppe, symmetrier av kvadrat, symmetries of the square]
tags: [begrep, tema/08]
---
# Dihedral group $D_n$

> [!abstract] Kort sagt
> Symmetriene til en regulær $n$-kant: $n$ rotasjoner og $n$ speilinger. $|D_n| = 2n$.

## $D_4$ – kvadratet (øving 8)
Kvadratet $Q_4$ med hjørner $(\pm1,\pm1)$. Elementene er avstandsbevarende lineære avbildninger som sender hjørner til hjørner.

| Element | Beskrivelse | Orden |
|---|---|---|
| $e = id$ | gjør ingenting | 1 |
| $r$ | rotasjon 90° | 4 |
| $r^2$ | rotasjon 180° | 2 |
| $r^3$ | rotasjon 270° | 4 |
| $s_x$ | speiling i $x$-aksen | 2 |
| $s_y$ | speiling i $y$-aksen | 2 |
| $s_{d}$ | speiling i $y = x$ | 2 |
| $s_{d'}$ | speiling i $y = -x$ | 2 |

## Svar på øving 8
1. **Nøytralt element:** identitetsavbildningen.
2. **$s$ (speiling i $y=x$) har orden 2:** $s(x,y) = (y,x)$, så $s(s(x,y)) = (x,y)$, og $s\ne id$.
3. **Ikke abelsk:** $rs\ne sr$ (se [[Abelian group]]).
4. **Orden:** 8.
5. **Undergrupper:** rotasjonene $\{e, r, r^2, r^3\}$ (orden 4, syklisk, abelsk), $\{e, s\}$ for hver speiling (orden 2), $\{e, r^2, s_x, s_y\}$ (orden 4, abelsk, ikke syklisk).

> [!tip] Som matriser
> $r = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $s_d = \begin{pmatrix}0&1\\1&0\end{pmatrix}$. Da er sammensetning = matriseprodukt – og Casio kan regne tabellen for deg.

## Se også
[[Group]] · [[Symmetric group]]
