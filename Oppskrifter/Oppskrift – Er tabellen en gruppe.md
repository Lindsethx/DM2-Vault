---
tags: [oppskrift, tema/08]
---
# Oppskrift – Er multiplikasjonstabellen en gruppe?

**Brukes på:** eksamen 2025 oppg. 8, 2021 oppg. 15. Se [[Cayley table]].

## Steg
1. **Latinsk kvadrat?** Hvert element nøyaktig én gang i **hver rad** og **hver kolonne**. Nei → ikke gruppe (forklar med kansellering: $xz = yz\Rightarrow x = y$).
2. **Nøytralt element:** rad lik overskriften.
3. **Inverser:** finnes $e$ i hver rad (og kolonne)? (Automatisk for latinske kvadrater.)
4. **Assosiativitet:** vanligvis gitt. Hvis ikke: test noen trippel.
5. **Abelsk?** Symmetrisk om diagonalen.
6. **Syklisk?** Finn orden til hvert element (gå $g, g^2, g^3, \dots$ i tabellen). Orden $= |G|$ for noen $g$ → syklisk.

> [!example] Eksamen 2025, tabell (3)
> | · | x | y | z | w |
> |---|---|---|---|---|
> | x | x | y | z | w |
> | y | y | w | x | z |
> | z | z | x | w | y |
> | w | w | z | y | x |
>
> - $e = x$ (første rad = overskrift)
> - $w\cdot w = x = e$ → $|w| = 2$
> - $y^2 = w$, $y^3 = w\cdot y = z$, $y^4 = z\cdot y = x$ → $|y| = 4 = |G|$ → **syklisk**

> [!tip] Orden fra tabellen
> Diagonalen viser $g^2$. Står $e$ der, har $g$ orden 1 eller 2.
