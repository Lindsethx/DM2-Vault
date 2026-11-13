---
tags: [oppskrift, tema/06]
---
# Oppskrift – Er relasjonen refleksiv/symmetrisk/antisymmetrisk/transitiv?

**Brukes på:** eksamen oppg. 6 (hvert år). Se [[Relation]].

## Steg 0 – forenkle betingelsen først (formel-relasjoner)

Før du tester noe: rydd opp i `xRy iff …`.

- **Forekommer `y`?** Hvis ikke, er hvert `x` som passerer testen relatert til **alle** `y`.
- **Kan betingelsen bli sann?** `x·x + 6 < 6` er `x² < 0` – aldri sant. `x + 3 > x` – alltid sant.

| Utfall | R er | Refl. | Sym. | Antisym. | Trans. |
|---|---|---|---|---|---|
| aldri sann | tom | ❌ | ✅ | ✅ | ✅ |
| alltid sann | full | ✅ | ✅ | ❌ (≥2 elem.) | ✅ |

**Hvorfor:** symmetri, antisymmetri og transitivitet er *hvis*-setninger. Uten par er venstresiden alltid usann, og implikasjonen **vakuøst sann**. Refleksivitet er det eneste kravet som forlanger at noe finnes.

## Endelig liste av par

| Egenskap | Sjekk | Moteksempel-form |
|---|---|---|
| [[Reflexive\|Refleksiv]] | $(a,a)$ for **alle** $a$ | «$(d,d)\notin R$» |
| [[Symmetric\|Symmetrisk]] | hvert par snudd finnes | «$(a,b)\in R$ men $(b,a)\notin R$» |
| [[Antisymmetric\|Antisymmetrisk]] | ingen $a\ne b$ med begge veier | «$(a,b),(b,a)\in R$, $a\ne b$» |
| [[Transitive\|Transitiv]] | for hvert $(a,b)$ og $(b,c)$: $(a,c)$ finnes | «$(a,b),(b,c)\in R$ men $(a,c)\notin R$» |

> [!tip] Transitivitet systematisk
> Sorter parene etter første element. For hvert par $(a,b)$: slå opp alle par som starter med $b$ og sjekk at $(a,\cdot)$ finnes.

## Uendelig mengde (definert med formel)
**Ja-svar → generelt bevis:**
- Refleksiv: «La $a$ være vilkårlig. [vis $aRa$].»
- Symmetrisk: «Anta $aRb$, altså [definisjon]. Da … så $bRa$.»
- Antisymmetrisk: «Anta $aRb$ og $bRa$. [bruk definisjonene, ta tilfeller som $b = 0$]. Altså $a = b$.»
- Transitiv: «Anta $aRb$ og $bRc$, altså $\dots = 2n$ og $\dots = 2m$. [kombiner]. Altså $aRc$.»

**Nei-svar → ett konkret moteksempel** med tall.

## Konklusjon
- R + S + T → [[Equivalence relation|ekvivalensrelasjon]]
- R + A + T → [[Partial order|partiell ordning]]; + alle sammenlignbare → [[Total order|total]]
- Mangler en egenskap → si hvilken.

> [!casio] Casio med relasjonsmatrise
> Mat A = $M_R$.
> - Refleksiv: diagonalen.
> - Symmetrisk: `Mat A - Trn Mat A` = 0?
> - Transitiv: `Mat A × Mat A` – posisjoner med tall $> 0$ må være 1 i Mat A.
