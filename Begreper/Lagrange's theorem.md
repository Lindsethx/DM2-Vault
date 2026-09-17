---
aliases: [Lagranges teorem, Lagrange, Lagrange theorem]
tags: [begrep, tema/10]
---
# Lagrange's theorem (Lagranges teorem)

> [!abstract] Kort sagt
> $G$ endelig, $H$ undergruppe ⇒ $|H|$ **deler** $|G|$:
> $$|G| = |H|\cdot[G:H]$$

## Bevisidé
Sideklassene av $H$ deler $G$ i biter som alle har størrelse $|H|$. Så $|G|$ = (antall biter)·$|H|$.

## Korollarer – det du faktisk bruker
1. **Elementorden deler gruppeorden:** $|g|$ deler $|G|$ (fordi $|g| = |\langle g\rangle|$).
2. $g^{|G|} = e$ for alle $g$ → gir [[Euler's theorem|Euler]] og [[Fermat's little theorem|Fermat]].
3. **Primtallsorden ⇒ syklisk**, og bare trivielle undergrupper.
4. Har $G$ undergrupper av orden $a$ og $b$, er $|G|$ delelig med $\operatorname{lcm}(a,b)$.

## Typiske eksamensspørsmål

| Spørsmål | Resonnement |
|---|---|
| Mulige ordener for $H$ når $\lvert G\rvert = 30$? | divisorene: 1, 2, 3, 5, 6, 10, 15, 30 |
| $\lvert P_{211}\rvert = 210$, $70<\lvert H\rvert<210$? | divisorer av 210 i intervallet: kun **105** |
| Har $P_{55}$ elementer av orden 3? | $\varphi(55) = 40$, $3\nmid 40$ → nei |
| $g\ne e$, $g^2 = e$ ⇒ $\lvert G\rvert$ partall? | $\{e,g\}$ er undergruppe av orden 2 → $2\mid\lvert G\rvert$ |
| $\lvert H\rvert = 2$, $\lvert K\rvert = 8$ ⇒ $\lvert G\rvert\ge16$? | Nei! $\mathbb{Z}/8$ er moteksempel. Men $\lvert G\rvert\ge 8$ og partall ✔ |

> [!warning] Omvendt gjelder ikke generelt
> At $d\mid|G|$ betyr **ikke** at det finnes en undergruppe av orden $d$ (men for sykliske grupper gjør det det).

## Se også
[[Oppskrift – Lagrange-argumenter]] · [[Coset]] · [[10 Lagrange]]
