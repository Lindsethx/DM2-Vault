---
aliases: [gruppe, grupper, gruppeaksiomer, group axioms]
tags: [begrep, tema/08]
---
# Group (gruppe)

> [!abstract] Kort sagt
> En mengde $G$ med en [[Binary operation|binær operasjon]] $\cdot$ som oppfyller:
> 1. **[[Associativity|Assosiativitet]]:** $(a\cdot b)\cdot c = a\cdot(b\cdot c)$
> 2. **[[Neutral element|Nøytralt element]]:** finnes $e$ med $a\cdot e = e\cdot a = a$
> 3. **[[Inverse element|Inverser]]:** hver $a$ har $a^{-1}$ med $a\cdot a^{-1} = a^{-1}\cdot a = e$

(Lukkethet er innebygd i «binær operasjon».)

## Eksempler og ikke-eksempler

| Struktur | Gruppe? | Hvorfor |
|---|---|---|
| $(\mathbb{Z}, +)$ | ✔ | $e = 0$, $a^{-1} = -a$ |
| $(\mathbb{N}, +)$ | ✘ | ingen inverser |
| $(\mathbb{Z}, -)$ | ✘ | ikke assosiativ |
| $(\mathbb{R}\setminus\{0\}, \cdot)$ | ✔ | $e = 1$ |
| $(\mathbb{Z}/n, +)$ | ✔ | [[Integers modulo n]] |
| $(P_n, \cdot_n)$ | ✔ | [[Multiplicative group Pn]] |
| $D_4$ | ✔ | [[Dihedral group]] |

## Standardresultater
- $e$ er entydig, og hver invers er entydig.
- $(ab)^{-1} = b^{-1}a^{-1}$ (sokker og sko: av i omvendt rekkefølge).
- Kanselleringsloven: $ab = ac\Rightarrow b = c$.

## Se også
[[Oppskrift – Er tabellen en gruppe]] · [[Subgroup]] · [[08 Gruppeteori]]
