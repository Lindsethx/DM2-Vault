---
tags: [quiz, delprøve]
aliases: [Delprøve 2, Test 2, Quiz 2, Delprøve2]
---
# Delprøve 2 (Test 2) – oversikt

[[00 Hjem|← Hjem]] · [[00 Quiz-oversikt|Quiz-oversikt]] · [[00 Delprøve 1]] · [[00 Delprøve 2 – tidligere forsøk|Tidligere forsøk]]

> [!info] Fakta om prøven
> - **Tema 4–6:** [[04 Automater og regex|Languages/Machines/Regex]], [[05 Korrekte programmer|Correct programs]], [[06 Relasjoner|Relations]]
> - **30 minutter**, lukkes automatisk når tida går ut
> - Delpoeng på alle oppgaver (0,30 / 0,40 …) – svar på alt
> - Ett forsøk per uke, beste teller
> - Samme signeringskode-rutine som [[00 Delprøve 1#Sjekkliste før du starter|delprøve 1]]: åpne signeringsoppgaven først

## Oppgavetypene som har dukket opp

| Type                                       | Hva du gjør                                  | Oppskrift                                                                      |
| ------------------------------------------ | -------------------------------------------- | ------------------------------------------------------------------------------ |
| Regex fra positive/negative eksempler      | 4 bokser, totallsmetoden                     | [[#1. Regex fra eksempler (de fire boksene)]]                                  |
| Regex-supersett («accepts at least»)       | forenkle, så dekk hvert ledd                 | [[Oppskrift – Regex-supersett (visuell)]]                                      |
| EBNF/grammatikk → NFA 5-tuppel             | én transisjon per `\|`, F for slutt          | [[Oppskrift – Grammatikk og NFA]]                                              |
| NFA → høyreregulær grammatikk              | `[X,[a,Y]]`, `[X,[Y]]`, `[X,[]]`             | [[Oppskrift – Grammatikk og NFA]]                                              |
| Minimere DFA                               | tabell med gruppebokstav, splitt til stabilt | [[Oppskrift – Minimere DFA (visuell)]]                                         |
| Refinement: Introduce Constant (InC)       | mønstermatching mot regelen                  | [[Refinement rules]]                                                           |
| Refinement: Introduce Local Variable (InV) | navn vs. verdi, utvid frame                  | [[Refinement rules]]                                                           |
| Refinement: Rewrite (Rew4)                 | bytt E1 med E2 i resten av posten            | [[#13. Refinement: Rewrite (Rew4)]]                                            |
| Hvilke implementasjoner er korrekte        | svekk pre, styrk post, kjør koden            | [[Oppskrift – Er koden korrekt (refinement)]]                                  |
| Relasjonsmatrise → partiell ordning        | rad = første tall, lukk transitivt           | [[Oppskrift – Relasjonsmatrise, ekvivalens vs partiell ordning]]               |
| Relasjonsmatrise → **ekvivalensrelasjon**  | finn klumper, symmetrisk matrise             | [[Oppskrift – Relasjonsmatrise, ekvivalens vs partiell ordning]]               |
| Ekvivalensklasser mod n                    | rest i {0..n−1}, grupper                     | [[Oppskrift – Ekvivalensklasser og partisjon]]                                 |
| Ekvivalens **og** partiell ordning         | kollapser til diagonalen                     | [[#9. Ekvivalensrelasjon OG partiell ordning samtidig]]                        |
| Invers og komposisjon av relasjoner        | snu par · kjede x→y→z                        | [[#14. Invers og komposisjon av relasjoner]]                                   |
| Temporal logikk (LTL)                      | oversett frase for frase                     | [[Oppskrift – Temporal logikk]]                                                |
| Relasjonsegenskaper fra en formel          | forenkle først, så fire sjekker              | [[#16. Relasjonsegenskaper: refleksiv, symmetrisk, antisymmetrisk, transitiv]] |
| Sortere betingelser etter styrke           | færre løsninger = sterkere                   | [[#10. Sortere betingelser etter styrke]]                                      |
| «Sterkere enn X» ut fra premisser          | kan den holde samtidig med ¬X?               | [[#11. Hvilke betingelser er sterkere enn X]]                                  |

---

## 1. Regex fra eksempler (de fire boksene)

Alle de positive ordene har samme form, f.eks. `rrpbbbh` = `rr` + `p` + `bbb` + `h`. Hver boks styrer én bokstavgruppe, i rekkefølge.

**Totallsmetoden.** For hver boks, still nøyaktig to ja/nei-spørsmål om de **positive** ordene:

1. Finnes et positivt ord **uten** denne bokstaven?
2. Finnes et positivt ord med **to eller flere**?

| Svar | Symbol |
| --- | --- |
| nei, nei | bare bokstaven (nøyaktig én) |
| ja, nei | `?` |
| nei, ja | `+` |
| ja, ja | `*` |

> [!example] Fasit fra forsøk
> **Positive:** agh, aghhh, caghhh, cahh, cahhhh, ccah, ccahhhhh, cccah, ccccahhhh, ccccahhhhh
> **Negative:** a, aah, aggh, cag, ccaagghh, cccaaah, cccggh, ccggg, ccggghhh, h
> Svar: `c*` `a` `g?` `h+`
>
> **Positive:** bbbh, pbbbbbh, rpbbbbh, rpbbh, rpbh, rrpbbbh, rrrbbbbbh, rrrbbbh, rrrbh, rrrrrbbbh
> **Negative:** b, bhh, h, pppbh, ppph, rrpbbbhh, rrppbbh, rrrhh, rrrphh, rrrppbb
> Svar: `r*` `p?` `b+` `h`

**Kontroller mot de negative til slutt.** Hver negativ må falle på minst ett ledd. Leddene **uten** symbol gjør ofte mest arbeid – `h` alene stopper både «mangler h» og «to h-er».

> [!warning] Fellen
> Ikke prøv å «trekke fra» et negativt ord fra et positivt. De negative sier bare *hvor stramt* hvert ledd må være, ett ledd om gangen.

## 2. Hvilke regex aksepterer minst det samme

Full visuell gjennomgang med dekningstabell: [[Oppskrift – Regex-supersett (visuell)]].

Spørsmålet er **supersett**: alternativet må godta alt `ex` godtar. Å godta *mer* er greit.

**Steg 1 – forenkle doble operatorer.**

| Skrevet | Er egentlig |
| --- | --- |
| `z++` = `(z+)+` | `z+` |
| `[A-J]??` | `[A-J]?` |
| `z**`, `z*+`, `z+*` | `z*` |

Grunn: å sette sammen «én eller flere z» flere ganger gir fortsatt bare en rekke z-er.

**Steg 2 – lag 2–3 testord i ytterkantene** av språket: det korteste lovlige, ett med gjentakelse, ett uten den valgfrie delen.

> [!example] `ex = z++[A-J]??` → `z+[A-J]?`
> Testord: `z` (ingen bokstav) og `zz` (flere z).
>
> | Alternativ | `z` | `zz` | Supersett? |
> |---|---|---|---|
> | `z+[A-J]?` | ✔ | ✔ | **✔** |
> | `z*[A-J]?` | ✔ | ✔ | **✔** |
> | `z*[A-J]*` | ✔ | ✔ | **✔** |
> | `z+[A-J]*` | ✔ | ✔ | **✔** |
> | `z?[A-J]?` · `z?[A-J]*` | ✔ | ✘ | ✘ |
> | `z*[A-J]+` · `z+[A-J]+` · `z?[A-J]+` | ✘ | ✘ | ✘ |
>
> **Mønsteret:** z-delen må ha `+` eller `*` (`?` stopper på én z). Bokstavdelen må ha `?` eller `*` (`+` tvinger fram en bokstav `ex` ikke krever).

## 3. Grammatikk → NFA som 5-tuppel

**Hver `|` er en egen transisjon.** Det er her poeng ryker – ta med alle alternativene.

| Produksjon | Transisjon |
| --- | --- |
| `X → a Y` | `[X,a,Y]` |
| `X → a` | `[X,a,F]` |
| `X → Y` | `[X,epsilon,Y]` |

> [!example] Fasit fra 0,30-forsøket
> `H → jH \| mS \| rG`, `G → H \| jS \| mH`, `S → cT \| f \| mT`, `T → fL`, `L → H \| c \| f`
>
> - **States** = {H,G,S,T,L,**F**} – F må med
> - **Alphabet** = {j,m,r,c,f}
> - **Transitions** = `[H,j,H]`, `[H,m,S]`, `[H,r,G]`, `[G,epsilon,H]`, `[G,j,S]`, `[G,m,H]`, `[S,c,T]`, `[S,f,F]`, `[S,m,T]`, `[T,f,L]`, `[L,epsilon,H]`, `[L,c,F]`, `[L,f,F]`
> - **Start state** = H · **Final States** = {**F**}, ikke den siste ikke-terminalen

> [!tip] Tellekontroll
> Antall transisjoner = totalt antall alternativer på alle høyresider. Her 3+3+3+1+3 = **13**.

**Skriv `epsilon` som ren tekst** i innskrivingsfeltet når oppgaven sier det – ε-symbolet kan bli avvist av automatretting.


Motsatt vei, og **et annet format**. Ikke bland de to.

| Format | Brukes til |
| --- | --- |
| `[X,a,Y]` | NFA-transisjoner (oppgave 3) |
| `[X,[a,Y]]` | grammatikkregler (denne oppgaven) |

| Pil i automaten | Regel |
| --- | --- |
| X —a→ Y | `[X,[a,Y]]` |
| X —ε→ Y | `[X,[Y]]` (enhetsproduksjon, **ikke** ordet epsilon) |
| X har dobbeltsirkel | `[X,[]]` |

> [!example] Fasit fra forsøk
> Terminals {n,u,v,p}, Nonterminals {O,K,Y,Q,X,A}, startsymbol O, kun O aksepterende:
> `[O,[]]`, `[O,[n,K]]`, `[O,[n,A]]`, `[K,[u,X]]`, `[K,[u,Y]]`, `[Y,[Q]]`, `[Q,[v,Q]]`, `[Q,[p,K]]`, `[Q,[p,X]]`, `[X,[u,O]]`, `[X,[Y]]`, `[A,[v,Y]]`, `[A,[K]]`

> [!warning] Sjekk før du leverer
> 1. **Pilretningen** på lange linjer – zoom inn på pilspissen, ikke gjett.
> 2. **Hvilke tilstander har dobbeltsirkel** – bare de får `[X,[]]`. En selvløkke som overlapper sirkelen gjør bildet vanskelig å lese.
> 3. Antall regler = antall piler (+ én tom regel per aksepterende tilstand).

## 5. Refinement: Introduce Constant (InC)

Ren mønstermatching. Match spesifikasjonen mot regelens venstreside, les av metavariablene, sett inn i høyresiden.

```
Regel:  {pre} v,x:=v',x' | rel
   [=   CON C:T | C=x . {C=x and pre} v,x:=v',x' | rel
```

> [!example] Fasit (1,00)
> **Spec:** `{ m >= p } m,p:=m',p' | p' <= m`, innfør konstant N av type Nat med verdi 2.
> **Svar:** `CON N:Nat | N=2 . {N=2 and m >= p} m,p:=m',p' | p' <= m`

Det eneste som endrer seg: du pakker alt inn i `CON … .` og limer `N=2 and` foran den gamle preconditionen. Frame og postcondition kopieres uendret.

**Hvorfor `N=2` to steder:** én gang som skranke på konstanten, én gang i preconditionen slik at det videre beviset faktisk får bruke verdien.

## 6. Refinement: Introduce Local Variable (InV)

```
Regel:  {pre} v:=v' | rel
   [=   VAR l:T . l:=E; {pre} v,l:=v',l' | rel
```

> [!warning] Den store fellen: `E` betyr to ting
> I **regelen** er `E` en plassholder for *initialverdien*. I **oppgaven** er `E` ofte navnet på variabelen. De har ingenting med hverandre å gjøre.
>
> Les regelen med beskrivende navn mens du matcher:
> `VAR ⟨navn⟩:⟨type⟩ . ⟨navn⟩:=⟨startverdi⟩; {pre} v,⟨navn⟩:=v',⟨navn⟩' | rel`
>
> Regel: venstre side av `:` er et **navn**, høyre side av `:=` er en **verdi**.

> [!example] Fasit
> **Spec:** `{ 1 < t and t = g } t,n,g:=t',n',g' | g' <= t`, innfør lokal variabel E av type Nat med initialverdi 2.
> **Svar:** `VAR E:Nat . E:=2; {1 < t and t = g} t,n,g,E:=t',n',g',E' | g' <= t`

**Det som lett glemmes:** frame-en utvides med den nye variabelen – `t,n,g` → `t,n,g,E` og `t',n',g'` → `t',n',g',E'`. Det er hele poenget med regelen.

## 7. Hvilke implementasjoner er korrekte wrt. spesifikasjonen

`{pre} kode | post` er en kontrakt: *hvis pre holder ved start, garanterer jeg post ved slutt.*

**Tre krav som må holde samtidig:**

| # | Krav | Retning |
| --- | --- | --- |
| 1 | Svekk preconditionen | spec-pre ⇒ impl-pre |
| 2 | Styrk postconditionen | impl-post ⇒ spec-post |
| 3 | Koden oppfyller sin egen post | kjør koden og sjekk |

**Kjør koden først** – det tar fem sekunder og låser svaret.

> [!example] Fasit (forsøket ble 0,00 med «None of the above»)
> **Spec:** `{ e=9 } e,p := e',p' | p>18`. Koden `e := 15; p := e+5` gir alltid **p = 20**.
>
> | Precondition | `e=9 ⇒ pre`? | | Postcondition | gyldig? |
> |---|---|---|---|---|
> | `10<14` | ✔ (alltid sann) | | `p>18` | ✔ |
> | `e=9` | ✔ (identisk) | | `p≥18` | ✘ (p=18 bryter p>18) |
> | `14≤10` | ✘ (alltid usann) | | `p=19` | ✘ (koden gir 20) |
>
> **Riktige:** `{e=9} … \| p>18` og `{10<14} … \| p>18`.
>
> Ni alternativer, men bare **seks vurderinger** – tre preconditions og tre postconditions. Regn dem én gang, fyll ut mekanisk.

> [!warning] De to fellene
> - **`14≤10` er alltid usann**, og `e=9` impliserer ikke noe usant. «Usann precondition = alt lov» gjelder *motsatt* vei.
> - **`p=19` er sterkere enn `p>18`**, men koden leverer 20. Styrking hjelper ikke hvis koden ikke gjør det posten påstår.

## 8. Relasjonsmatrise → partiell ordning

> [!warning] Les krav 2 først
> Samme oppsett finnes i to varianter: **partial order** og **equivalence relation**. De gir helt forskjellige matriser.
> Full sammenligning: [[Oppskrift – Relasjonsmatrise, ekvivalens vs partiell ordning]].

**Retningen: `[a,b]` = rad a, kolonne b.** Les det som «fra a til b». Første tall peker alltid på raden.

> [!warning] Dette er den feilen som går igjen oftest
> Transponering er dokumentert tre ganger i samme økt. **Kontroll:** tell enere i rad 1. Er raden tom mens flere av de gitte parene starter med 1, har du snudd.

**Hva «add mandatory 1's» betyr:** parene du fikk er ufullstendige. Legg til nøyaktig de 1-erne reglene *tvinger* fram, ikke flere.

1. **Refleksivitet:** hele diagonalen → 1, uansett hva som var gitt
2. **Transitivitet:** finnes a→b og b→c, må a→c inn
3. Gjenta steg 2 til ingenting nytt dukker opp
4. **Antisymmetri:** sjekk at ingen par går begge veier (bryter den, er oppgaven feil lest)
5. Resten = 0

> [!example] Fasit: S = {1..5}, relasjoner {[3,5],[4,4],[4,5],[1,2],[1,4],[5,5]}
> Diagonalen mangler [1,1],[2,2],[3,3]. Transitivt: [1,4]+[4,5] → **[1,5]**.
>
> |  | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|
> | **1** | 1 | 1 | 0 | 1 | 1 |
> | **2** | 0 | 1 | 0 | 0 | 0 |
> | **3** | 0 | 0 | 1 | 0 | 1 |
> | **4** | 0 | 0 | 0 | 1 | 1 |
> | **5** | 0 | 0 | 0 | 0 | 1 |

> [!example] Fasit: relasjoner {[3,4],[3,5],[1,4],[4,5],[3,3],[2,5]}
> Legg til diagonalen ([1,1],[2,2],[4,4],[5,5]) og transitivt [1,4]+[4,5] → **[1,5]**. Totalt 10 enere.
>
> |  | 1 | 2 | 3 | 4 | 5 |
> |---|---|---|---|---|---|
> | **1** | 1 | 0 | 0 | 1 | 1 |
> | **2** | 0 | 1 | 0 | 0 | 1 |
> | **3** | 0 | 0 | 1 | 1 | 1 |
> | **4** | 0 | 0 | 0 | 1 | 1 |
> | **5** | 0 | 0 | 0 | 0 | 1 |

> [!tip] Sluttkontroll
> I disse oppgavene havner alle 1-ere **på eller over diagonalen**. Ser du en ener under diagonalen uten søsken over, har du sannsynligvis transponert et par.

## 9. Ekvivalensrelasjon OG partiell ordning samtidig

Kombinasjonen tvinger R til å være **likhetsrelasjonen** – bare diagonalen.

**Beviset er to linjer:** anta `[a,b] ∈ R` med `a ≠ b`. Symmetri (fra ekvivalens) gir `[b,a] ∈ R`. Antisymmetri (fra partiell ordning) gir da `a = b`. Motsigelse. Og begge krever refleksivitet, så hele diagonalen må være med.

> [!example] Fasit
> R over {0..9}, ekvivalensrelasjon **og** partiell ordning → R = {[0,0],[1,1],…,[9,9]}.
> Av alternativene er bare **[1,1]** og **[9,9]** riktige. Opplysningen om at (1,9) ∉ R er bare et hint, ikke nødvendig.

> [!tip] Varianter
> | Krav | Hva R kan være |
> |---|---|
> | Ekvivalens + partiell ordning | nøyaktig diagonalen |
> | Symmetrisk + antisymmetrisk (uten refleksivitet) | en **delmengde** av diagonalen |
> | Bare ekvivalens | disjunkte klasser av valgfri størrelse |
> | Bare partiell ordning | hvilken som helst konsistent hierarkisk struktur |
>
> Kjernen: symmetri sier «går det én vei, går det andre veien», antisymmetri sier «går det begge veier, er det samme element». Sammen: det går aldri mellom to forskjellige elementer.

## 10. Sortere betingelser etter styrke

**Gjør hver betingelse om til en løsningsmengde. Færre løsninger = sterkere.** «A impliserer B» betyr at A sin mengde ligger inni B sin.

> [!example] Fasit
> | Betingelse | Mengde | Plass |
> |---|---|---|
> | $x^2 < 0$ | ∅ | **strongest** |
> | $x^2-16x+63=0$ | {7, 9} | strong |
> | $x \in \{7,9,10\}$ | {7,9,10} | medium |
> | $x > 6$ | $(6,\infty)$ | weak |
> | $x > 4$ | $(4,\infty)$ | weakest |

> [!warning] To feller
> - **Den tomme mengden er alltid sterkest.** En betingelse ingen oppfyller impliserer alt, gratis (usann venstreside). Føles bakvendt.
> - **{7,9} er sterkere enn {7,9,10}.** Intuisjonen «flere elementer = sterkere» er feil vei.

## 11. Hvilke betingelser er sterkere enn X

**Skriv om alle premissene til implikasjoner først.** Mange premisser er samme utsagn i forkledning.

| Skrevet | Som implikasjon |
| --- | --- |
| $b \lor \neg d$ | $d \Rightarrow b$ |
| $d \lor \neg w$ | $w \Rightarrow d$ |
| $\neg d \Rightarrow \neg f$ | $f \Rightarrow d$ (kontrapositiv) |

«P er sterkere enn ¬d» betyr: **P kan aldri være sann samtidig med d**.

> [!example] Fasit – premisser $b\lor\neg d$, $d\Rightarrow b$, $d\lor\neg w$, $\neg d\Rightarrow\neg f$
> Forenklet: $d\Rightarrow b$, $w\Rightarrow d$, $f\Rightarrow d$.
> **Riktige: $\neg b \land d$ og $\neg d \land b$.**
>
> - $\neg b \land d$ er **umulig** under premissene ($d$ tvinger fram $b$) → selvmotsigende → sterkere enn alt. Samme prinsipp som $x^2<0$ over.
> - $\neg d \land b$ inneholder $\neg d$ direkte.
> - **Fellene $f$ og $w$:** de ser ut til å peke mot $\neg d$ fordi de står i premisser med negasjon, men kontrapositivt **krever** de $d$. Motsatt vei.
> - $\neg d \lor b$, $\neg f \lor d$, $f \lor d$, $\neg d \lor \neg w$, $b$, $d$: alle kan holde med $d$ = T.

## 12. Gyldige konklusjoner fra premisser

Dukket opp i begge delprøvene. Lås variablene først, så er resten mekanisk.

1. **Lås atomer:** premisser som er én variabel eller en $\land$ gir verdier direkte
2. **Kjør resten:** sett inn i hver $\lor$ og $\Rightarrow$. Sann venstreside låser høyresiden (modus ponens); ellers er premisset bare oppfylt
3. **Sjekk alternativene:** bare låste variabler → regn ut. Fri variabel → må holde for **begge** verdier. Implikasjon → sjekk venstresiden først

> [!example] Premisser: $u\lor g$, $\neg g\Rightarrow\neg r$, $\neg v\Rightarrow\neg g$, $\neg r\land u$, $v$
> Låst: $r$ = F, $u$ = T, $v$ = T. **$g$ er fri.**
> Gyldige: $\neg r$, $r\Rightarrow v$, $\neg v\Rightarrow r$ – de to siste fordi venstresiden er usann.
> Ikke gyldige: alt med $g$ ($v\land g$, $\neg g$, $r\lor g$), og $\neg v\lor r$ (som **ikke** er det samme som $\neg v\Rightarrow r$; den ekvivalente formen er $v\lor r$).

> [!tip] Hurtigregler
> | Form | Rask sjekk |
> |---|---|
> | $A\land B$ | én F → **ugyldig** |
> | $A\lor B$ | én låst T → **gyldig** |
> | $A\Rightarrow B$ | A = F → **gyldig** |
> | inneholder fri variabel | står den og faller på den? → **ugyldig** |

## 13. Refinement: Rewrite (Rew4)

```
Regel:  v:=v' | E1=E2 and rel[E1]
   [=   v:=v' | E1=E2 and rel[E2]
```

Postconditionen inneholder en likhet `E1 = E2`. Regelen lar deg bytte ut `E1` med `E2` **i resten av postconditionen**. Likheten selv blir stående – det er den som gir deg retten til å bytte.

> [!example] Fasit
> **Spec:** `{ z > x } x,s,z:=x',s',z' | x = 3 * 2 and s' = x + 2`
>
> | Metavariabel | Her |
> |---|---|
> | `E1` | `x` |
> | `E2` | `3 * 2` |
> | `rel[E1]` | `s' = x + 2` |
> | `rel[E2]` | `s' = 3 * 2 + 2` |
>
> **Svar:** `{ z > x } x,s,z:=x',s',z' | x = 3 * 2 and s' = 3 * 2 + 2`

> [!warning] To feller
> - **Ikke regn ut.** Skriv `3 * 2 + 2`, ikke `8`. Rew4 er ren substitusjon og evaluerer ingenting – forenkling er et annet steg med en annen regel.
> - **Skriv hele setningen på nytt** fra `{`. Samme feil som i InV: å stoppe midt i postconditionen koster poeng.

## 14. Invers og komposisjon av relasjoner

| Operasjon | Definisjon |
| --- | --- |
| $R^{-1}$ | alle par `[y,x]` der `[x,y] ∈ R` – snu hvert par |
| $R \circ S$ | alle `[x,z]` der det finnes en `y` med `[x,y] ∈ R` **og** `[y,z] ∈ S` |

**Metoden for komposisjon:** gå gjennom R **ett par om gangen**. Ta andretallet (`y`) og let i S etter par som **starter** med samme tall. Hvert treff gir `[x,z]`.

> [!warning] De tre feilene
> 1. **Ulik y i de to parene.** `[4,7]` og `[4,1]` har ikke felles y – det er `[4,7]` og `[7,1]` som hører sammen. Skriv x/y over det ene paret og y/z over det andre, og sjekk at y-ene stemmer.
> 2. **Kopiere S-paret som svar.** `[7,8] ∈ R` + `[8,8] ∈ S` gir `[7,8]`, ikke `[8,8]`. Svaret er alltid `[x,z]`: førstetallet fra R-paret, andretallet fra S-paret.
> 3. **Stoppe på første treff.** Én y kan gi flere treff i S. Gå gjennom **alle** S-par som starter med y.

> [!example] Fasit – $R = \{[4,7],[4,9],[7,6],[7,8]\}$, $S = \{[1,1],[2,4],[4,1],[7,1],[7,4],[8,1],[8,8]\}$
> $R^{-1} = \{[7,4],[9,4],[6,7],[8,7]\}$
>
> | R-par | y | S-par som starter med y | Gir |
> |---|---|---|---|
> | [4,7] | 7 | [7,1], [7,4] | [4,1], [4,4] |
> | [4,9] | 9 | ingen | — |
> | [7,6] | 6 | ingen | — |
> | [7,8] | 8 | [8,1], [8,8] | [7,1], [7,8] |
>
> $R \circ S = \{[4,1],[4,4],[7,1],[7,8]\}$
>
> $R \circ R$: samme oppskrift, men slå opp i R begge steder. Bare `[4,7]` gir noe, siden R kun har par som starter med 4 eller 7:
> $R \circ R = \{[4,6],[4,8]\}$

> [!tip] Oppsett som holder styr på det
> Sett opp en tabell med én rad per R-par: `R-par | y | treff | resultat`. Rader uten treff skriver du en strek på – da ser du at du har vært gjennom alle.

## 15. Temporal logikk (LTL)

Oversett setningen **frase for frase**, utenfra og inn. Hver frase er én operator.

| Frase | Operator |
| --- | --- |
| «always», «alltid» | **G** (globally) |
| «eventually», «possible that», «til slutt» | **F** (finally) |
| «next», «i neste steg» | **X** |
| «continuous», «forever», «permanent» | **G** |
| «leads to», «fører til» | **⇒** |

> [!example] «It is always possible that a sunset leads to a continuous sunrise.»
> ```
> It is always   possible that   (a sunset   leads to   a continuous sunrise)
>      G              F             sunset       ⇒           G sunrise
> ```
> **Svar: `GF(sunset ⇒ G sunrise)`**
>
> Distraktoren var `GF(sunset ⇒ FG sunrise)` – en **F for mye**. «Continuous sunrise» er bare `G sunrise`.

> [!tip] De to kombinasjonene som forveksles
> | Form | Betydning |
> |---|---|
> | **GF φ** | «uendelig ofte», «alltid mulig» – φ skjer igjen og igjen, for alltid |
> | **FG φ** | «til slutt for alltid» – fra et visst punkt holder φ permanent |
>
> GF er «stadig vekk», FG er «stabiliserer seg». «Always possible» er alltid GF.

> [!warning] Sjekk variabelnavnene til slutt
> Setningen har som regel **to forskjellige** hendelser (sunset / sunrise). Å skrive samme navn på begge sider gjør formelen meningsløs – lett slurvefeil når man jobber fort.

Mer i [[Oppskrift – Temporal logikk]].

## 16. Relasjonsegenskaper: refleksiv, symmetrisk, antisymmetrisk, transitiv

### Tenk på relasjonen som piler

En relasjon er bare en samling piler mellom punkter. `[a,b] ∈ R` = «det går en pil fra a til b».

| Egenskap | På pilspråk | Formelt |
| --- | --- | --- |
| **Refleksiv** | hvert punkt har en løkke til seg selv | `[a,a] ∈ R` for **alle** a |
| **Symmetrisk** | hver pil har en returpil | `[a,b] ∈ R` ⟹ `[b,a] ∈ R` |
| **Antisymmetrisk** | ingen toveis-piler mellom **forskjellige** punkter | `[a,b]` og `[b,a]` ∈ R ⟹ `a = b` |
| **Transitiv** | hver to-stegs-vei har en snarvei | `[a,b]` og `[b,c]` ∈ R ⟹ `[a,c]` ∈ R |

> [!warning] Symmetrisk og antisymmetrisk er IKKE motsetninger
> En relasjon kan være begge deler samtidig – det skjer nøyaktig når den bare inneholder diagonalpar. Den kan også være ingen av delene. Se [[#9. Ekvivalensrelasjon OG partiell ordning samtidig]].

### Den avgjørende forskjellen: hvem krever at noe finnes?

Dette er nøkkelen til hele oppgavetypen.

- **Refleksivitet krever at noe finnes.** Den sier «for hver a *må* paret `[a,a]` være der». Ingen forutsetning, bare et krav.
- **De tre andre er hvis-setninger.** «*Hvis* du finner et par som …, *så* må også …» De sier ingenting om hva som må finnes.

Konsekvensen: finner du aldri noe par som oppfyller venstresiden, er implikasjonen automatisk sann. Det kalles **vakuøst sant** – samme prinsipp som at $x^2<0$ er sterkere enn alt i [[#10. Sortere betingelser etter styrke]].

### Steg 0: forenkle betingelsen FØR du tester noe

Når relasjonen er gitt med en formel (`xRy iff …`), er det nesten alltid en skjult forenkling. To ting å se etter:

1. **Forekommer `y` i det hele tatt?** Gjør den ikke det, avhenger relasjonen bare av `x`, og hvert `x` som passerer testen er relatert til **alle** `y`.
2. **Kan betingelsen i det hele tatt bli sann?** Rydd opp i ulikheten. `x·x + 6 < 6` er `x² < 0`, `x + 3 > x` er alltid sant, og så videre.

Det gir tre mulige utfall:

| Utfall                               | Hva det betyr                              |
| ------------------------------------ | ------------------------------------------ |
| Betingelsen er **aldri** sann        | R er **tom** – ingen par i det hele tatt   |
| Betingelsen er **alltid** sann       | R er **full** – alle par `[x,y]` er med    |
| Betingelsen avhenger av x og/eller y | vanlig oppgave, test hver egenskap for seg |

### Fasit for tom og full relasjon (over en ikke-tom mengde)

Får du ett av disse to utfallene, er resten av oppgaven gratis:

| | Tom relasjon | Full relasjon |
| --- | --- | --- |
| Refleksiv | ❌ | ✅ |
| Symmetrisk | ✅ | ✅ |
| Antisymmetrisk | ✅ | ❌ (hvis mengden har ≥ 2 elementer) |
| Transitiv | ✅ | ✅ |

**Tom:** de tre hvis-setningene er vakuøst sanne. Refleksivitet ryker fordi den krever at det finnes et par per element.

**Full:** alt finnes, så alle hvis-setningene er trivielt oppfylt – bortsett fra antisymmetri, som nettopp forbyr at både `[a,b]` og `[b,a]` er med når `a ≠ b`.

### Ellers: test én egenskap om gangen

| Egenskap | Ja-svar | Nei-svar |
| --- | --- | --- |
| Refleksiv | «La a være vilkårlig. [vis at aRa holder]» | ett konkret a der `[a,a] ∉ R` |
| Symmetrisk | «Anta aRb. Da … altså bRa» | ett par `[a,b] ∈ R` med `[b,a] ∉ R` |
| Antisymmetrisk | «Anta aRb og bRa. Da … altså a = b» | to **ulike** a, b med begge piler |
| Transitiv | «Anta aRb og bRc. Da … altså aRc» | `[a,b]`, `[b,c] ∈ R` men `[a,c] ∉ R` |

**Nei-svar trenger bare ett moteksempel med konkrete tall.** Ja-svar krever et generelt argument.

### Konklusjonen til slutt

| Kombinasjon | Navn |
| --- | --- |
| Refleksiv + symmetrisk + transitiv | [[Equivalence relation\|ekvivalensrelasjon]] |
| Refleksiv + antisymmetrisk + transitiv | [[Partial order\|partiell ordning]] |
| …og alle par sammenlignbare | [[Total order\|total ordning]] |

Mer, inkludert Casio-triks med relasjonsmatrise: [[Oppskrift – Relasjonsegenskaper]].

---

## Sjekkliste før du starter
- [ ] Signeringskode/oppgave 4 først, som i [[00 Delprøve 1]]
- [ ] Relasjonsmatrise: **`[a,b]` = rad a, kolonne b** – si det høyt for hvert par
- [ ] Matrise ferdig? Diagonalen full + transitiv lukning + tell enere
- [ ] NFA-oppgave: hvilket format? `[X,a,Y]` (automat) vs `[X,[a,Y]]` (grammatikk)
- [ ] Grammatikk → NFA: én transisjon per `|`, F i States **og** Final States
- [ ] Refinement: kjør koden og finn den faktiske verdien først
- [ ] Rew4: bytt ut, ikke regn ut – og skriv hele setningen på nytt
- [ ] Komposisjon: samme y i begge par, svaret er [x,z], sjekk alle treff
- [ ] LTL: «always possible» = GF, «continuous» = G, to ulike variabelnavn
- [ ] Relasjon gitt med formel: forenkle først – er den tom, full, eller uavhengig av y?
- [ ] InV: husk å utvide frame-en med den nye variabelen
- [ ] Regex: still de to ja/nei-spørsmålene per boks, kontroller mot de negative
- [ ] Skriv `epsilon` som tekst der oppgaven ber om det
- [ ] Svar på alt – det er delpoeng

## Se også
- [[00 Delprøve 2 – tidligere forsøk]] · [[00 Delprøve 1]] · [[00 Quiz-oversikt]]
- [[04 Automater og regex]] · [[05 Korrekte programmer]] · [[06 Relasjoner]]
- [[00 Cheatsheet – alt]] · [[00 Casio-guide]]
