---
tags: [oppskrift, tema/06]
aliases: [Relasjonsmatrise, Equivalence relation vs partial order, Matriseoppgaven, Krav 2]
---

´# Oppskrift – Relasjonsmatrise: ekvivalens vs. partiell ordning

[[00 Delprøve 2|← Delprøve 2]] · [[Oppskrift – Relasjonsegenskaper]] · [[06 Relasjoner]]

> [!warning] Les krav 2 før du gjør noe som helst
> De to variantene ser helt like ut i oppsettet, men gir helt forskjellige matriser. Ett ord skiller dem:
>
> - «… so that the final set of relations is an **equivalence relation**»
> - «… so that the final set of relations is a **partial order**»

## Hva krav 2 betyr

> «Then extend the set of relations by adding **mandatory** 1's so that the final set is …»

Parene du fikk er ikke ferdige. Legg til de 1-erne reglene **tvinger** fram — ikke én mer. Alt annet er 0.

Du har ikke lov til å legge til par du synes passer. Bare de som følger av reglene.

## De to variantene

| | Ekvivalensrelasjon | Partiell ordning |
| --- | --- | --- |
| Refleksiv | ✅ | ✅ |
| Transitiv | ✅ | ✅ |
| **Symmetrisk** | ✅ | — |
| **Antisymmetrisk** | — | ✅ |
| Matrisen blir | **symmetrisk** om diagonalen | 1-ene ligger **på eller over** diagonalen |
| Metode | finn klumper | diagonal + transitiv lukning |

## Variant A — ekvivalensrelasjon

![[ekvivalensrelasjon-lukning.png]]

**Snarveien:** en ekvivalensrelasjon er alltid en **partisjon**. Mengden deles i klasser, og innenfor en klasse er alt relatert til alt.

1. Skriv opp tallene
2. Strek mellom to tall som står i samme par (retningen spiller ingen rolle — symmetri gjør den irrelevant)
3. Hver sammenhengende klump er én klasse
4. Fyll 1 i hver celle der rad og kolonne er i samme klump

> [!example] Fasit: {1,2,3,4,5} med [3,4], [2,4], [5,5], [4,1]
> 3—4, 2—4 og 4—1 henger sammen → klassen {1,2,3,4}. 5 står alene.
>
> |  | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|
> | **1** | 1 | 1 | 1 | 1 | 0 |
> | **2** | 1 | 1 | 1 | 1 | 0 |
> | **3** | 1 | 1 | 1 | 1 | 0 |
> | **4** | 1 | 1 | 1 | 1 | 0 |
> | **5** | 0 | 0 | 0 | 0 | 1 |
>
> 4² + 1² = **17 enere**.

> [!example] Fasit: {1,2,3,4,5} med [5,2], [4,4], [2,3], [3,1]
> 5—2—3—1 henger sammen → klassen {1,2,3,5}. 4 står alene.
> 4² + 1² = **17 enere**, men en helt annen matrise.

**Hvorfor klumpene blir riktige** (du trenger ikke gjøre dette, men det forklarer snarveien): symmetri gjør hver pil toveis, og da tvinger transitivitet fram alle forbindelser mellom tall som deler en nabo.

```
[3,4] gir 3 → 4
[2,4] gir 2 → 4   →  symmetri gir 4 → 2
rute  3 → 4 → 2   →  transitivitet krever [3,2]
```

Tre tall rundt knutepunktet 4 gir seks slike ruter, altså alle par mellom 1, 2 og 3.

> [!tip] Tellekontroll
> Summer kvadratet av hver klassestørrelse. Klasser på 4 og 1 gir 16 + 1 = 17.

## Variant B — partiell ordning

Her er det **ingen** symmetri. Retningen på parene betyr alt.

1. Legg inn de gitte parene — `[a,b]` = **rad a, kolonne b**
2. Fyll hele diagonalen (refleksivitet)
3. Transitiv lukning: finnes `a → b` og `b → c`, legg til `a → c`
4. Gjenta steg 3 til ingenting nytt dukker opp
5. Resten er 0

> [!example] Fasit: {1,2,3,4,5} med [3,5], [4,4], [4,5], [1,2], [1,4], [5,5]
> Diagonalen mangler [1,1], [2,2], [3,3]. Transitivt: [1,4] + [4,5] → **[1,5]**.
>
> |  | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|
> | **1** | 1 | 1 | 0 | 1 | 1 |
> | **2** | 0 | 1 | 0 | 0 | 0 |
> | **3** | 0 | 0 | 1 | 0 | 1 |
> | **4** | 0 | 0 | 0 | 1 | 1 |
> | **5** | 0 | 0 | 0 | 0 | 1 |

> [!tip] Sluttkontroll
> Alle 1-ere skal ligge på eller over diagonalen. Ser du en ener under uten søsken over, har du sannsynligvis transponert et par.

## Den gjennomgående feilen

> [!warning] `[a,b]` = rad a, kolonne b
> Transponering er dokumentert fire ganger i øvingsarbeidet. Si paret høyt som «rad a, kolonne b» for hvert enkelt par før du setter noe.
>
> Symptom i variant B: rad 1 står tom selv om flere gitte par starter med 1.
> I variant A merkes det ikke, siden matrisen uansett blir symmetrisk — men parene havner likevel feil hvis du leser dem feil vei inn i klumpene.

## Se også
- [[00 Delprøve 2#8. Relasjonsmatrise → partiell ordning]]
- [[Oppskrift – Relasjonsegenskaper]] · [[Oppskrift – Ekvivalensklasser og partisjon]]
- [[Equivalence relation]] · [[Partial order]] · [[Relation matrix]]
