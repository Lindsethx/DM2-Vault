---
tags: [kapittel, tema/08]
aliases: [Kapittel 8, Introductory group theory]
---
# 8 · Introduksjon til gruppeteori

> [!info] Uke 42 · Grimaldi kap. 16.1–16.2 · Quiz 3 · Eksamen oppg. 8
> [[08 Øvingsoppgaver|Øvingsoppgaver]] · [[08 Eksamensoppgaver|Eksamensoppgaver]] · [[08 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
En [[Group|gruppe]] er en abstraksjon av «ting du kan kombinere og angre». Heltall under $+$, rotasjoner av et kvadrat, tall mod $n$ – alle følger de samme tre reglene:

1. [[Associativity|Assosiativitet]]
2. Et [[Neutral element|nøytralt element]] $e$
3. [[Inverse element|Inverser]]

(med en [[Binary operation|binær operasjon]] som holder deg inni mengden)

### Det du må kunne gjøre
- **Lese en [[Cayley table|multiplikasjonstabell]]:** finn $e$, inverser, sjekk latinsk kvadrat.
- **Regne [[Order of an element|orden]]** til elementer og til gruppa ([[Order of a group]]).
- **Finne [[Subgroup|undergrupper]]**, spesielt [[Cyclic group|sykliske]] $\langle g\rangle$.
- **Avgjøre** om en gruppe er [[Abelian group|abelsk]] eller syklisk (har en [[Generator|generator]]).
- **Algebra:** $(ab)^{-1} = b^{-1}a^{-1}$ og forenkling.

### Gruppene du møter

| Gruppe | Orden | Abelsk | Syklisk |
|---|---|---|---|
| [[Integers modulo n\|$\mathbb Z/n$]] | $n$ | ✔ | ✔ |
| [[Multiplicative group Pn\|$P_n$]] | $\varphi(n)$ | ✔ | noen ganger |
| [[Direct product\|$\mathbb Z/m\times\mathbb Z/n$]] | $mn$ | ✔ | ⟺ $\gcd(m,n)=1$ |
| [[Dihedral group\|$D_4$]] | 8 | ✘ | ✘ |
| [[Symmetric group\|$S_3$]] | 6 | ✘ | ✘ |
| $\mathbb R^\times$ | ∞ | ✔ | ✘ |

## Metoder
- [[Oppskrift – Er tabellen en gruppe]]
- [[Oppskrift – Orden og sykliske undergrupper]]

## På eksamen
Oppgave 8: identifiser gruppetabeller (2025), gruppealgebra (2024), undergrupper av $\mathbb R^\times$ (2023), undergrupper av $\mathbb Z/3\times\mathbb Z/3$ (2022), er $\mathbb Z/2\times\mathbb Z/3$ syklisk (2021).

> [!casio] Kalkulator
> Potenser og multipler mod $n$ med `MOD(Ans×g, n)` → [[00 Casio-guide#Modulær regning]]. $D_4$ som 2×2-matriser → [[00 Casio-guide#Matriser]].
