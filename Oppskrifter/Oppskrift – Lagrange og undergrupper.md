---
tags: [oppskrift, tema/10]
aliases: [Lagrange, Indeks, Index of subgroup, G:H, Ordenen til et element, Generert undergruppe]
---
# Oppskrift – Lagrange, indeks og orden

[[00 Delprøve 3|← Delprøve 3]] · [[10 Lagrange]] · [[08 Gruppeteori]] · [[Oppskrift – Gruppetabell for D3 (visuell)]]

> [!tip] Hele oppgaven er én brøk
> $$[G : H] = \frac{|G|}{|H|}$$
> Du skal aldri gjøre noe annet enn å finne de to tallene og dele. Jobben ligger i å telle riktig.

## Steg 1 – finn |G|

| Gruppa | Orden | Hvorfor |
| --- | --- | --- |
| `(ℤ/2)^×n` | `2ⁿ` | n båser, hver med 2 valg |
| `(ℤ/m)^×n` | `mⁿ` | n båser, hver med m valg |
| `ℤ/n` | `n` | tallene 0 … n−1 |
| `Dₙ` (dihedral) | `2n` | n rotasjoner + n speilinger |
| `Pₙ` | antall tall < n uten felles faktor med n | se [[00 Delprøve 3#Invers mod n]] |
| `Sₙ` | `n!` | alle permutasjoner |

> [!warning] Den vanligste tellefeilen
> `(ℤ/2)^×5` har **ikke** orden 5. `n` er antall båser, ikke ordenen. `|G| = 2⁵ = 32`.

> [!warning] Dₙ-fella
> `D₄` er «dihedral group **of order 8**» — altså symmetriene til et **kvadrat**, ikke en 8-kant. Tallet i navnet er antall hjørner, ordenen er det dobbelte.

## Steg 2 – finn |H|

### Variant A: H er listet opp

Tell elementene. Ferdig.

> [!example] `H = {[0,0,0,0,0], [0,0,1,0,1], [0,1,0,0,0], [0,1,1,0,1]}`
> Fire vektorer → `|H| = 4`

### Variant B: H = ⟨σ⟩ (generert av ett element)

Da er `|H| = ordenen til σ` = minste `k > 0` der `σᵏ = e`.

**For en rotasjon på θ grader:** gang opp til du treffer et helt antall runder.

| θ i `D₄` | σ² | σ³ | σ⁴ | Orden |
| --- | --- | --- | --- | --- |
| 0° | – | – | – | **1** |
| 90° | 180° | 270° | 360° ✅ | **4** |
| 180° | 360° ✅ | | | **2** |
| 270° | 540° | 810° | 1080° ✅ | **4** |

Fortegnet spiller ingen rolle: −180° har samme orden som 180°.

Formel hvis du vil ha den: `orden = 360 / gcd(360, |θ|)`

**For en speiling:** alltid orden **2**. Speiler du to ganger, er du tilbake der du startet.

## Steg 3 – del

$$[G : H] = \frac{|G|}{|H|}$$

> [!tip] Lagrange som gratis kontroll
> `|H|` **må** gå opp i `|G|`. Får du et desimaltall, har du telt feil et sted — ikke rund av.

## Fasit fra forsøk

> [!example] a) `G = (ℤ/2)^×5`, H listet med 4 elementer
> `|G| = 2⁵ = 32` · `|H| = 4` · `[G:H] = 32/4 = **8**` ✅

> [!example] b) `D₄`, σ = rotasjon −180°
> `|D₄| = 8` · σ² = −360° = identiteten, så `|⟨σ⟩| = 2` · `[D₄:⟨σ⟩] = 8/2 = **4**` ✅

> [!warning] Notasjon
> Skriv `[G : H]`, ikke `[G/H]`. `G/H` er kvotientgruppa — et beslektet, men annet objekt. Svaret er det samme tallet, men notasjonen kan trekke poeng.

## Hva indeksen faktisk teller

`[G:H]` er antall **sideklasser** — hvor mange kopier av `H` som trengs for å fylle `G`. Derfor er det alltid et helt tall, og derfor er Lagrange sant.

## Se også
- [[00 Delprøve 3]] · [[10 Lagrange]] · [[08 Gruppeteori]]
- [[Oppskrift – Gruppetabell for D3 (visuell)]] · [[Subgroup]] · [[Group]]
