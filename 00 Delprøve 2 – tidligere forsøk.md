---
tags: [quiz, delprøve]
aliases: [Tidligere forsøk delprøve 2, Test 2 attempts]
---
# Delprøve 2 – tidligere forsøk

[[00 Delprøve 2|← Delprøve 2]] · [[00 Hjem|Hjem]]

> [!info] Kilde
> Notatene er hentet fra skjermbilder av «Attempt review» på matric.uia.no (Test 2, tema 4–6) og fra egne arbeidsark gjennomgått i oktober 2026. **Dette er ikke en komplett forsøksoversikt** som for [[00 Delprøve 1 – tidligere forsøk|delprøve 1]] – bare de oppgavene det finnes dokumentasjon på. Legg til flere etter hvert som forsøk tas.

## Dokumenterte oppgaver

| Score | Oppgavetype | Hva som skjedde |
| --- | --- | --- |
| 1,00 | Regex fra eksempler (`c* a g? h+`) | riktig på første forsøk |
| 1,00 | Refinement InC (konstant N:Nat = 2) | riktig |
| 0,40 | — (delvis, ikke dokumentert) | |
| 0,30 | Grammatikk → NFA 5-tuppel | bare **én** transisjon per regel, glemt F |
| 0,00 | Hvilke implementasjoner er korrekte | svarte «None of the above» – to var riktige |

---

## Hva gikk galt – og hva som er riktig

### Grammatikk → NFA (0,30)
Bare én transisjon per regel ble skrevet. **Hver `|` er en egen transisjon.** I tillegg manglet `F` både i `States` og som `Final States` – det ble skrevet `{L}` (siste ikke-terminal) i stedet for `{F}`.

Riktig svar hadde 13 transisjoner: 3+3+3+1+3 = antall alternativer på høyresidene. Full fasit i [[00 Delprøve 2#3. Grammatikk → NFA som 5-tuppel]].

### Hvilke implementasjoner er korrekte (0,00)
«None of the above» ble krysset av. Riktig var **to** alternativer:
`{e=9} e:=15; p:=e+5 | p>18` og `{10<14} e:=15; p:=e+5 | p>18`.

To ting ble misforstått:
- `14≤10` er **alltid usann**, og `e=9 ⇒ (noe alltid usant)` er usant. Svekking går fra spec-pre **til** impl-pre, ikke motsatt.
- `p=19` er logisk sterkere enn `p>18`, men koden gir `p = 20`. Krav 3 (koden oppfyller sin egen post) ble hoppet over.

Full gjennomgang i [[00 Delprøve 2#7. Hvilke implementasjoner er korrekte wrt. spesifikasjonen]].

### Relasjonsmatrise – transponering (gjentatt tre ganger)
Den klart mest vedvarende feilen i øvingsarbeidet. `[a,b]` ble lest som rad b, kolonne a.

Symptom: **rad 1 står tom** selv om flere av de gitte parene starter med 1, og enerne ligger under diagonalen.

Fiks: si paret høyt som «rad a, kolonne b» for hvert enkelt par før du setter noe. Sluttkontroll: alle enere skal ligge på eller over diagonalen.

### Partiell ordning – glemt steg 2
I to av matriseoppgavene ble de gitte parene lagt inn riktig, men diagonalen og den transitive lukningen ble ikke lagt til. «Add mandatory 1's» betyr nettopp dette:
1. hele diagonalen (refleksivitet)
2. a→b og b→c gir a→c (transitivitet), gjenta til ingenting nytt
3. ikke legg til noe annet

### NFA → grammatikk – feil format
Første forsøk blandet NFA-formatet `[B,n,L]` inn i grammatikkoppgaven, og skrev `[L,epsilon,V]` for en ε-pil. Riktig er `[B,[n,L]]` og `[L,[V]]` – en enhetsproduksjon, uten ordet epsilon.

### Refinement InV – navn vs. verdi
Regelens `E` (initialverdi) ble forvekslet med oppgavens variabelnavn `E`. Resultatet ble `NAT 2:E . 2:=E; …`. I tillegg ble frame og postcondition droppet.

Riktig: `VAR E:Nat . E:=2; {1 < t and t = g} t,n,g,E:=t',n',g',E' | g' <= t` – merk at frame-en **utvides** med `E`/`E'`.

### Komposisjon av relasjoner – tre feil på rad
1. **Feil y.** `[4,7]` ble koblet med `[4,1]` – to ulike y-er. Riktig partner er `[7,1]`.
2. **S-paret kopiert som svar.** `[7,8] ∈ R` + `[8,8] ∈ S` ble skrevet som `[8,8]`. Svaret er `[x,z]` = `[7,8]`.
3. **Stoppet på første treff.** `y = 8` gir to treff i S, så `[7,1]` manglet.

Fasit og tabelloppsett i [[00 Delprøve 2#14. Invers og komposisjon av relasjoner]].

### Rewrite (Rew4) – halv setning levert
Substitusjonen ble funnet riktig (`E1 = x`, `E2 = 3*2`), men svaret stoppet midt i postconditionen: `… | x=3·2 and s'`. Samme mønster som InV-oppgaven. Skriv alltid hele setningen fra `{` når substitusjonen er funnet.

### Temporal logikk – G vs. FG
«A continuous sunrise» ble lest som `FG sunrise`. «Continuous» alene er bare `G`. I tillegg ble `sunrise` skrevet som `sunset` i siste linje – sjekk alltid at de to hendelsene har forskjellige navn.

### Regex – feil strategi
Første tilnærming prøvde å «trekke fra» negative ord fra positive i en tredje kolonne. Det fører ingen vei. Riktig metode er totallsmetoden per boks – se [[00 Delprøve 2#1. Regex fra eksempler (de fire boksene)]].

Konkret feil i utkastet: `r?` der det skulle være `r*` (fordi `rrrrrbbbh` er positiv), og `p*` der det skulle være `p?` (ingen positiv har to p-er).

---

## Oppgaver som ble løst riktig (fasit til gjenbruk)

| Oppgave | Svar |
| --- | --- |
| Regex, positive agh/cahh/ccccahhhhh … | `c*` `a` `g?` `h+` |
| Regex, positive bbbh/rpbh/rrrrrbbbh … | `r*` `p?` `b+` `h` |
| Supersett av `z++[A-J]??` | `z+[A-J]?`, `z*[A-J]?`, `z*[A-J]*`, `z+[A-J]*` |
| InC: konstant N:Nat = 2 | `CON N:Nat \| N=2 . {N=2 and m >= p} m,p:=m',p' \| p' <= m` |
| InV: lokal variabel E:Nat = 2 | `VAR E:Nat . E:=2; {1 < t and t = g} t,n,g,E:=t',n',g',E' \| g' <= t` |
| Korrekte implementasjoner av `{e=9} … \| p>18` | `{e=9} … \| p>18` og `{10<14} … \| p>18` |
| Ekvivalensklasser mod 13 av S (20 elementer) | 11 klasser: {1,14}, {−11,2}, {16}, {−9,4,17}, {19}, {7,20}, {−18,−5,8}, {−17,−4}, {10}, {−15}, {−14,12} |
| R er ekvivalensrelasjon **og** partiell ordning | bare diagonalen → [1,1] og [9,9] av alternativene |
| Styrkesortering | $x^2<0$ · $x^2-16x+63=0$ · $x\in\{7,9,10\}$ · $x>6$ · $x>4$ |
| Sterkere enn $\neg d$ | $\neg b \land d$ og $\neg d \land b$ |
| Gyldige konklusjoner ($u\lor g$, …, $v$) | $\neg r$, $r\Rightarrow v$, $\neg v\Rightarrow r$ |
| Matrise {[3,5],[4,4],[4,5],[1,2],[1,4],[5,5]} | rad1 `11011`, rad2 `01000`, rad3 `00101`, rad4 `00011`, rad5 `00001` |
| Matrise {[3,4],[3,5],[1,4],[4,5],[3,3],[2,5]} | rad1 `10011`, rad2 `01001`, rad3 `00111`, rad4 `00011`, rad5 `00001` |
| Rew4 på `{z>x} x,s,z:=x',s',z' \| x=3*2 and s'=x+2` | `{ z > x } x,s,z:=x',s',z' \| x = 3 * 2 and s' = 3 * 2 + 2` |
| $R^{-1}$ for $R=\{[4,7],[4,9],[7,6],[7,8]\}$ | {[7,4],[9,4],[6,7],[8,7]} |
| $R \circ S$ (med $S$ fra samme oppgave) | {[4,1],[4,4],[7,1],[7,8]} |
| $R \circ R$ | {[4,6],[4,8]} |
| Supersett av `y[a-j]**` | `y+[a-j]*`, `y*[a-j]*`, `y?[a-j]*` |
| «It is always possible that a sunset leads to a continuous sunrise» | `GF(sunset ⇒ G sunrise)` |
| NFA → grammatikk (O,K,Y,Q,X,A) | `[O,[]]`, `[O,[n,K]]`, `[O,[n,A]]`, `[K,[u,X]]`, `[K,[u,Y]]`, `[Y,[Q]]`, `[Q,[v,Q]]`, `[Q,[p,K]]`, `[Q,[p,X]]`, `[X,[u,O]]`, `[X,[Y]]`, `[A,[v,Y]]`, `[A,[K]]` |

---

## Feilmønstre å trene på

1. **Transponering av relasjonspar** – den desidert hyppigste. Tre gjentakelser i samme økt.
2. **Glemme at `|` betyr flere transisjoner** i grammatikk→NFA.
3. **Hoppe over krav 3** i refinement: koden må faktisk levere det posten påstår.
4. **Blande formatene** `[X,a,Y]` og `[X,[a,Y]]`.
5. **Glemme den transitive lukningen** etter at de gitte parene er på plass.
6. **Lese «usann precondition» som gratis-pass** – retningen er spec-pre ⇒ impl-pre.
7. **Levere halve svaret** i refinement-oppgaver – frame og postcondition må alltid skrives ut.
8. **Feil y i komposisjon**, eller å stoppe på første treff.
