---
tags: [oppskrift, tema/08]
aliases: [D3, Dihedral group, Gruppetabell, Symmetrigruppe trekant, Multiplication table D3]
---
# Oppskrift – Gruppetabell for D₃ (visuell)

[[00 Delprøve 3|← Delprøve 3]] · [[08 Gruppeteori]] · [[Oppskrift – Lagrange og undergrupper]]

> [!tip] Hele oppsettet i ett bilde
> ![[d3-oppsett.png]]

## Den ene innsikten som gjør oppgaven enkel

> [!warning] Første faktor er et **bilde**. Andre faktor er noe du **GJØR** med bildet.
> Ikke slå opp to trekanter og prøv å slå dem sammen. Tegn `a`, utfør `b` på den, les av hvor du havnet.

Plassene (topp, venstre, høyre) står stille. Det er **tallene** som flytter seg mellom dem.

## Steg 0 – mapp de seks stillingene

Skriv `(topp, venstre, høyre)` for hver:

| Navn | topp | venstre | høyre | Type |
| --- | --- | --- | --- | --- |
| `id` | 1 | 2 | 3 | rotasjon |
| `r1` | 3 | 1 | 2 | rotasjon |
| `r2` | 2 | 3 | 1 | rotasjon |
| `t1` | 1 | 3 | 2 | speiling |
| `t2` | 3 | 2 | 1 | speiling |
| `t3` | 2 | 1 | 3 | speiling |

Dette er **hele fasiten**. Et produkt kan ikke ende opp som noe annet enn én av disse seks.

## Steg 1 – bevegelsestabellen

Hva hver bevegelse gjør med båsene:

| Bevegelse | Hva den gjør |
| --- | --- |
| `id` | ingenting |
| `r1` | flytt alt én plass: topp → venstre → høyre → topp |
| `r2` | samme, men to plasser |
| `t1` | bytt venstre og høyre, topp står |
| `t2` | bytt topp og høyre, venstre står |
| `t3` | bytt topp og venstre, høyre står |

> [!tip] Speilingene er lette å huske
> `t1` holder **topp** i ro, `t2` holder **venstre** i ro, `t3` holder **høyre** i ro.

## Steg 2 – regn ut a · b

1. Tegn stillingen til `a` (første faktor)
2. Utfør bevegelsen `b` på den (andre faktor)
3. Les av hvilken av de seks stillingene du endte i – det er svaret

> [!example] `r1 · t2`
> `r1` = (3, 1, 2). `t2` sier bytt topp og høyre, venstre står:
> topp 3 ↔ høyre 2 → (2, 1, 3) = **`t3`**

> [!example] `r2 · t2`
> `r2` = (2, 3, 1). Bytt topp 2 ↔ høyre 1 → (1, 3, 2) = **`t1`**

## Steg 3 – sluttkontroll

> [!warning] Latinsk kvadrat
> I den ferdige tabellen må **hver rad og hver kolonne** inneholde alle seks navnene nøyaktig én gang. Står et navn to ganger i samme rad, har du regna feil et sted.

Flere gratis sjekker:
- Diagonalen for `id`-raden og `id`-kolonna er bare en kopi av navnene
- rotasjon · rotasjon = rotasjon
- rotasjon · speiling = speiling, og speiling · speiling = rotasjon

## Den ferdige tabellen

> [!tip] Rad = venstre faktor (utføres først). Kolonne = høyre faktor.
> Les `a · b` som: finn **rad** `a`, gå bort til **kolonne** `b`.

| **a · b** | **id** | **r1** | **r2** | **t1** | **t2** | **t3** |
| --- | --- | --- | --- | --- | --- | --- |
| **id** | id | r1 | r2 | t1 | t2 | t3 |
| **r1** | r1 | r2 | id | t2 | t3 | t1 |
| **r2** | r2 | id | r1 | t3 | t1 | t2 |
| **t1** | t1 | t3 | t2 | id | r2 | r1 |
| **t2** | t2 | t1 | t3 | r1 | id | r2 |
| **t3** | t3 | t2 | t1 | r2 | r1 | id |

### Mønstre du kan lese rett ut av den

- **Øverste venstre kvadrant** (rotasjon · rotasjon) gir bare rotasjoner
- **Nederste høyre kvadrant** (speiling · speiling) gir bare rotasjoner
- **De to andre kvadrantene** gir bare speilinger
- **Diagonalen i speilingsblokka** er `id`: hver speiling er sin egen invers (`t1 · t1 = id`)
- **Rotasjonene** er inverse parvis: `r1 · r2 = id`

> [!warning] D₃ er ikke abelsk
> `r1 · t1 = t2`, men `t1 · r1 = t3`. Rekkefølgen betyr noe, så du kan **ikke** speile tabellen om diagonalen.

> [!warning] Sjekk navngivingen før du stoler blindt på tabellen
> Tabellen ser lik ut hver gang **så lenge oppgaven navngir speilingene likt** (`t1` holder topp i ro, `t2` venstre, `t3` høyre) og `r1` er 120° mot klokka. Bruk én celle som stikkprøve mot [[#Steg 2 – regn ut a · b|båse-metoden]] før du fyller resten fra hukommelsen.

## Vanlige feil

> [!warning]
> 1. **Å behandle andre faktor som et bilde.** Da prøver du å «legge sammen» to trekanter, og det gir ingen mening.
> 2. **Å tro at målet er å komme tilbake til startstillingen.** Målet er å lande i én av de seks og navngi den.
> 3. **Å flytte plassene i stedet for tallene.** Båsene står bom stille.

## Se også
- [[00 Delprøve 3]] · [[08 Gruppeteori]] · [[08 Cheatsheet]]
- [[Oppskrift – Lagrange og undergrupper]] · [[Group]] · [[Subgroup]]
