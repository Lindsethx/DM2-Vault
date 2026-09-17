---
tags: [kapittel, tema/10]
aliases: [Kapittel 10, Lagrange's theorem and applications]
---
# 10 · Lagranges teorem og anvendelser

> [!info] Uke 44 · Grimaldi kap. 16.3–16.4 · Quiz 4 · Eksamen oppg. 10
> [[10 Øvingsoppgaver|Øvingsoppgaver]] · [[10 Eksamensoppgaver|Eksamensoppgaver]] · [[10 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Ett teorem med mange konsekvenser:

> [!abstract] [[Lagrange's theorem|Lagranges teorem]]
> For en endelig gruppe $G$ og undergruppe $H$: $|H|$ deler $|G|$, og $|G| = |H|\cdot[G:H]$.

### Hvorfor er det sant?
[[Coset|Sideklassene]] $gH$ deler $G$ i like store, disjunkte biter. Antall biter er [[Index of a subgroup|indeksen]] $[G:H]$.

### Konsekvensene du bruker
1. Orden til et element deler $|G|$.
2. $g^{|G|} = e$ → gir [[Euler's theorem]] og [[Fermat's little theorem]].
3. Grupper av primtallsorden er sykliske.
4. Ingen undergruppe/element har orden som ikke deler $|G|$.

### Anvendelse: primtallstesting
[[Fermat primality test|Fermat-testen]]: $a^{n-1}\not\equiv 1\pmod n$ beviser at $n$ er sammensatt. Men Carmichael-tall (som 1105) lurer testen.

### Anvendelse: kodeteori
Antall sideklasser av kodeordene $C$ i $(\mathbb Z/2)^n$ er $2^{n-k}$ – det avgjør om alle 1-bits-feil kan rettes. Se [[Coset leader decoding]].

## Metoder
- [[Oppskrift – Lagrange-argumenter]]
- [[Oppskrift – Fermat-test og modpotens]]

## På eksamen
Oppgave 10: sanne/usanne påstander om ordener (2025), $g^2 = e$ ⇒ $|G|$ partall (2024), orden av undergruppe i $P_{211}$ (2023), maksimal indeks i $D_4$ (2022). 2021: mulige ordener, Fermat-test på 1105.
