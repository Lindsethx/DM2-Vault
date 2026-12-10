---
tags: [quiz, delprøve]
aliases: [Delprøve 3, Test 3, Quiz 3, Delprøve3]
---
# Delprøve 3 (Test 3) – oversikt

[[00 Hjem|← Hjem]] · [[00 Quiz-oversikt|Quiz-oversikt]] · [[00 Delprøve 2]]

> [!info] Fakta om prøven
> - **Tema 7–10:** [[07 Rekurrensrelasjoner|Rekurrensrelasjoner]], [[08 Gruppeteori|Gruppeteori]], [[09 Pn og modulær aritmetikk|ℤ/n]], [[10 Lagrange|Lagrange]]
> - Samme format som [[00 Delprøve 2]]: 30 minutter, delpoeng, ett forsøk per uke

## Oppgavetypene som har dukket opp

| Type | Hva du gjør | Oppskrift |
| --- | --- | --- |
| Gruppetabell for D₃ | tegn `a`, utfør `b`, les av stillingen | [[Oppskrift – Gruppetabell for D3 (visuell)]] |
| Gruppetabell for (Pₙ, •ₙ) | `(a · b) mod n` | [[#(P_n, •_n) — multiplikativ gruppe mod n]] |
| Invers mod n | slå opp, eller prøv `a·1, a·2, …` til du får 1 | [[#Invers mod n]] |
| Undergrupper: ikke-triviell og ekte | `H ≠ {e}` **og** `H ≠ G` | [[#Ikke-triviell vs. ekte]] |
| Lagrange / indeks | `[G:H] = \|G\| / \|H\|` | [[Oppskrift – Lagrange og undergrupper]] |
| Orden til `(ℤ/2)^×n` | n båser, hver med 2 valg → `\|G\| = 2ⁿ` | [[#Orden til produktgrupper]] |
| Indeks av ⟨σ⟩ i Dₙ | finn ordenen til σ, så del | [[Oppskrift – Lagrange og undergrupper]] |
| Rekurrensrelasjon fra ordtelling | se på **slutten** av ordet | [[#Rekurrens fra ordtelling (A-start, A-slutt, ingen to X på rad)]] |
| Løse rekurrens, dobbel rot | `(A + Bn)rⁿ` | [[07 Rekurrensrelasjoner]] |
| Påstander om løsninger (avkryssing) | tell oppgitte verdier, bruk de fire reglene | [[#«Hvilke påstander om løsninger er sanne» (avkryssing)]] |

---

## Gruppetabell for D₃

Hovednote: [[Oppskrift – Gruppetabell for D3 (visuell)]]

![[d3-oppsett.png]]

> [!tip] Den ene setningen
> Første faktor er et **bilde**. Andre faktor er noe du **GJØR** med bildet.

### Den ferdige tabellen

Rad = venstre faktor (utføres først). Kolonne = høyre faktor.

| **a · b** | **id** | **r1** | **r2** | **t1** | **t2** | **t3** |
| --- | --- | --- | --- | --- | --- | --- |
| **id** | id | r1 | r2 | t1 | t2 | t3 |
| **r1** | r1 | r2 | id | t2 | t3 | t1 |
| **r2** | r2 | id | r1 | t3 | t1 | t2 |
| **t1** | t1 | t3 | t2 | id | r2 | r1 |
| **t2** | t2 | t1 | t3 | r1 | id | r2 |
| **t3** | t3 | t2 | t1 | r2 | r1 | id |

> [!warning] Ta én stikkprøve før du fyller fra hukommelsen
> Tabellen er bare identisk hver gang hvis oppgaven navngir elementene likt (`t1` holder topp i ro, `r1` = 120° mot klokka). Sjekk én celle med båse-metoden først.

D₃ er **ikke** abelsk: `r1 · t1 = t2`, men `t1 · r1 = t3`. Ikke speil tabellen om diagonalen.

---

## Ikke-triviell vs. ekte

To ord som utelukker hver sin ytterkant:

| Ord | Betyr | Utelukker |
| --- | --- | --- |
| **ikke-triviell** | `H ≠ {e}` | undergruppa som bare består av identiteten |
| **ekte (proper)** | `H ≠ G` | hele gruppa seg selv |

«Ikke-triviell ekte undergruppe» = alt **mellom** de to ytterpunktene.

> [!warning] Fella
> «Ikke-triviell» betyr ikke «faktisk finnes». Det er en størrelsesbetingelse, ikke en eksistensbetingelse.

---

## Orden til produktgrupper

`(ℤ/2)^×n` betyr **n båser**, hver med 2 mulige verdier:

$$|(\mathbb{Z}/2)^{\times n}| = 2^n$$

> [!example] `(ℤ/2)^×4` med en undergruppe av orden 8
> `|G| = 2⁴ = 16`, ikke 4. Indeksen blir `[G:H] = 16/8 = **2**`.

> [!example] `(ℤ/2)^×5` med H = {[0,0,0,0,0], [0,0,1,0,1], [0,1,0,0,0], [0,1,1,0,1]}
> `|G| = 2⁵ = 32`, `|H| = 4` → `[G:H] = 32/4 = **8**`

Full oppskrift med ordenen til σ, Dₙ-fella og Lagrange-kontrollen: [[Oppskrift – Lagrange og undergrupper]]

> [!warning] Fella
> Å lese `n` som ordenen til gruppa i stedet for antall båser. `n` er eksponenten.

---

## (P_n, •_n) — multiplikativ gruppe mod n

Helt annen oppgave enn D₃, selv om den også heter «gruppetabell». Her er elementene **tall**, og operasjonen er `a •ₙ b = (a · b) mod n`.

| | D₃ | (P₇, •₇) |
| --- | --- | --- |
| Elementene | stillinger av en trekant | tall: 1, 2, 3, 4, 5, 6 |
| Operasjonen | utfør bevegelse b på bilde a | gang sammen, ta rest mod 7 |
| Framgangsmåte | tegn, flytt båser, les av | regn `a·b`, trekk fra n til du er under n |

**Hvilke tall er med i Pₙ:** de som er innbyrdes primiske med n (ingen felles faktor).
- `n` primtall → alle tall 1 … n−1 er med, så `|Pₙ| = n − 1`
- `P₈ = {1, 3, 5, 7}` — partallene deler faktor med 8

> [!example] P₇
> 2•5 = 10 − 7 = **3** · 6•5 = 30 − 28 = **2** · 4•4 = 16 − 14 = **2** · 6•6 = 36 − 35 = **1**

> [!casio] Casio fx-CG50
> `MOD(a×b, n)` under OPTN → F6 → INTEGER. Se [[00 Casio-guide]].

> [!tip] Sluttkontroll
> Samme latinske kvadrat som i D₃: hver rad og kolonne skal inneholde alle elementene nøyaktig én gang.


---

## Invers mod n

`a⁻¹ mod n` er tallet `b` slik at `a · b ≡ 1 (mod n)`.

### Oppslagstabell (a = 20–60, n = 40–60)

![[inverse_table_20-60.png|1400]]

> [!tip] Hvis tallene blir for små
> Klikk på bildet i lesemodus — Obsidian åpner det i full størrelse, og der kan du scrolle for å zoome og dra for å panorere. Høyreklikk → «Open in default app» gir deg det i Preview om du vil ha det ved siden av.

Rad = `a`, kolonne = `n`. En strek «–» betyr at `a` og `n` har en felles faktor, og da **finnes ingen invers**.

> [!example] Les av
> Rad 37, kolonne 48 → **13**. Kontroll: `37 · 13 = 481 = 10 · 48 + 1` ✅

> [!warning] Tabellen dekker bare a = 20–60 og n = 40–60
> Utenfor det må du regne selv. Og husk at den gir **én** representant — alle tall som er kongruente med den mod n er like riktige.

### Når du må regne det ut selv

**Finnes det en invers?** Bare hvis `gcd(a, n) = 1`. Ellers er svaret «ingen invers», og det er ofte hele poenget med oppgaven.

**Metode 1 – prøv deg fram (raskest for små n):** gå gjennom `a·1, a·2, a·3, …` mod n til du treffer 1.

**Metode 2 – utvidet Euklid:** kjør Euklids algoritme på `a` og `n`, og bakover-substituer til du har `a·b + n·k = 1`. Da er `b` inversen.

> [!casio] Casio fx-CG50
> `MOD(a×b, n)` under OPTN → F6 → INTEGER. Sett inn kandidater til du får 1. Se [[00 Casio-guide]].

> [!tip] Kontroller alltid
> Gang `a` med svaret, ta mod n. Får du ikke 1, er det feil. Det tar to sekunder.

### Hvorfor det betyr noe

- `Pₙ` består nettopp av de tallene som **har** invers mod n
- Hvert element i en gruppe må ha en invers — det er et av gruppeaksiomene
- I tabellen for `(Pₙ, •ₙ)` er inversene cellene der det står `1`


---

## Rekurrens fra ordtelling (A-start, A-slutt, ingen to X på rad)

Oppgaven er alltid den samme. Det eneste som endrer seg er **hvor mange bokstaver** som er i A og i X.

> [!tip] Den generelle formelen
> La `p = |A|` og `q = |X|`. Da er
> $$a_n = p \cdot a_{n-1} + p\,q \cdot a_{n-2}$$

### Oppsettet (skriv det slik hver gang)

| | Nest siste bokstav fra **A** | Nest siste bokstav fra **X** |
| --- | --- | --- |
| Hva er igjen foran | gyldig ord av lengde `n−1` | gyldig ord av lengde `n−2` |
| Antall valg | `p` (siste bokstav) | `q` (X-en) × `p` (siste bokstav) |
| Bidrag | `p · aₙ₋₁` | `p·q · aₙ₋₂` |

**Hvorfor det andre tilfellet hopper to plasser:** er nest siste bokstav fra X, *må* bokstaven før den være fra A — ellers får du to X-er ved siden av hverandre. Og et gyldig ord slutter nettopp på A, så det som står foran er et gyldig ord av lengde `n−2`.

### Framgangsmåte

1. Tell `p = |A|` og `q = |X|`
2. Sett inn: `aₙ = p·aₙ₋₁ + p·q·aₙ₋₂`
3. Flytt alt over på én side før du skriver i svarfeltet

> [!example] `|A| = 6`, `|X| = 6`
> `aₙ = 6·aₙ₋₁ + 36·aₙ₋₂`
>
> I svarfeltet: `a[n] - 6*a[n-1] - 36*a[n-2] = 0`

> [!example] `|A| = 4`, `|X| = 3`
> `aₙ = 4·aₙ₋₁ + 12·aₙ₋₂` → `a[n] - 4*a[n-1] - 12*a[n-2] = 0`

> [!tip] Kontroll med små n
> `a₁ = p` · `a₂ = p²` · `a₃ = p³ + p²q`
> Sett inn i formelen og se at det stemmer. Med p = q = 6: `a₃ = 216 + 216 = 432`, og `6·36 + 36·6 = 432` ✅

> [!warning] Svarsyntaks
> Oppgaven vil ha `a[n]`, ikke `aₙ`, og gange skrives med `*`. Flytt alt over på venstre side og sett `= 0`.

### Den generelle regelen å ta med videre

> [!tip] Se alltid på **slutten** av ordet
> Når en betingelse forbyr to like naboer, får du alltid to ledd: ett som fjerner én bokstav, og ett som fjerner **to**, fordi den forbudte bokstaven tvinger fram en bestemt nabo.


---

## «Hvilke påstander om løsninger er sanne» (avkryssing)

Oppgaven gir en rekurrens som `2xₙ + 8xₙ₋₁ + 4xₙ₋₂ = 0` og en liste påstander. Ingen av dem krever at du løser rekurrensen — ingen abc-formel, ingen røtter.

### Steg 0 – isoler nyeste ledd

```
2xₙ + 8xₙ₋₁ + 4xₙ₋₂ = 0
2xₙ = −8xₙ₋₁ − 4xₙ₋₂
 xₙ = −4xₙ₋₁ − 2xₙ₋₂
```

Og bakoverformelen, som du trenger overraskende ofte:

```
4xₙ₋₂ = −2xₙ − 8xₙ₋₁
 xₙ₋₂ = −(xₙ + 4xₙ₋₁)/2
```

### Hva «løsning» betyr

> En følge er en løsning hvis `2aₙ + 8aₙ₋₁ + 4aₙ₋₂ = 0` for **hvert** vindu av tre naboer.

Koeffisienten 2 hører til det **nyeste** tallet, 8 til det i midten, 4 til det **eldste**.

### De fire reglene som avgjør alt

| # | Regel | Hvorfor |
| --- | --- | --- |
| 1 | **Orden 2 → to _etterfølgende_ tall låser hele følgen** | og begge veier, så lenge koeffisienten foran `xₙ₋₂` ikke er null |
| 2 | **Homogen og lineær → `c · aₙ` er også en løsning** | alle ledd har nøyaktig én `x`, høyresida er 0 |
| 3 | **Startverdiene er helt frie** | det finnes ingen forbudte `a₀`, `a₁` |
| 4 | **Heltallskoeffisienter → heltallsfølge** | `−4` og `−2` er heltall, så ingenting blir brøk |

> [!warning] Den dyreste fella: «to **etterfølgende**», ikke «to stykker»
> Det er ikke antall like verdier som teller, men om de er **naboer**.
>
> | Gitt | Nok? | |
> | --- | --- | --- |
> | `a₄ = b₄` og `a₅ = b₅` | ja | naboer |
> | `a₅ = b₅` alene | **nei** | én verdi låser ingenting |
> | `a₃ = b₃` og `a₇ = b₇` | **nei** | ikke naboer |
> | `a₅ = a₆ = a₇ = 0` | ja | tre på rad, mer enn nok |
>
> **Motbevis for «én verdi holder»**, med `xₙ = 3xₙ₋₁ + 2xₙ₋₂`:
> følge a har `a₅ = 1, a₆ = 0` → `a₇ = 2`. Følge b har `b₅ = 1, b₆ = 1` → `b₇ = 5`.
> Begge er løsninger, like i n = 5, forskjellige fra n = 6.

### Snarveien: tell hvor mange verdier du får

> [!tip] Dette avgjør halvparten av påstandene på to sekunder
> - **To verdier oppgitt** (`a₀`, `a₁`) → alltid en gyldig løsning. Ingenting å sjekke.
> - **Tre eller flere** → regn ut den tredje selv og sammenlign. Avvik = ikke en løsning.

Grunnen: `a₂` er ikke et fritt valg, den er **tvunget** av `a₀` og `a₁`. Bygger du følgen selv, kan den ikke feile — du følger jo regelen mens du lager den. Får du `a₂` servert, må du sjekke.

### Fasit fra forsøk — `2xₙ + 8xₙ₋₁ + 4xₙ₋₂ = 0`

| Påstand | Svar | Begrunnelse |
| --- | --- | --- |
| `a₀=1, a₁=0` → heltall for alle n | **T** | regel 4 |
| `a₄=b₄, a₅=b₅` → `aₙ=bₙ` | **T** | regel 1, begge veier |
| `a₄=a₅=0` → `aₙ=0` | **T** | regel 1, med nullfølgen |
| `a₀=8, a₁=64, a₂=−269` kan være løsning | **F** | tre verdier → regn: `−4·64 − 2·8 = −272` ≠ −269 |
| `bₙ = 9aₙ` er også løsning | **T** | regel 2 |
| `a₀=−4, a₁=0` kan **ikke** være løsning | **F** | regel 3 — to frie verdier feiler aldri |

### Fasit fra forsøk 2 — `4xₙ − 12xₙ₋₁ − 8xₙ₋₂ = 0`

Isolert: `xₙ = 3xₙ₋₁ + 2xₙ₋₂`

| Påstand | Svar | Begrunnelse |
| --- | --- | --- |
| `a₅ = b₅` → `aₙ = bₙ` | **F** | bare **én** verdi — se fella over |
| `a₀=4, a₁=4` → kan ikke være løsning | **F** | regel 3, to frie verdier |
| `a₅=a₆=a₇=0` → `aₙ=0` | **T** | tre på rad, låst |
| `a₀=−1, a₁=2` → heltall | **T** | regel 4, koeffisientene 3 og 2 er heltall |
| `bₙ = 4aₙ` er også løsning | **T** | regel 2 |

> [!warning] Den som er lettest å gå glipp av
> `bₙ = 9aₙ`. Gang hele likningen med 9: `9·0 = 0`. Fortsatt en løsning. Enhver konstant fungerer.

### Stikkprøve når du er usikker

Bygg fire ledd og test ett vindu i originalformen.

> [!example] `a₀ = −4, a₁ = 0`
> `a₂ = −4·0 − 2·(−4) = 8` · `a₃ = −4·8 − 2·0 = −32`
>
> Test `(−4, 0, 8)`: `2·8 + 8·0 + 4·(−4) = 16 + 0 − 16 = 0` ✅

> [!warning] Tall kan avkrefte, ikke bevise
> Finner du ett vindu som ikke gir 0, er påstanden død. Stemmer tallene, må begrunnelsen komme fra reglene over — en påstand om «alle n» kan du ikke regne deg til.


## Se også
- [[00 Delprøve 2]] · [[00 Eksamensoversikt]] · [[08 Gruppeteori]] · [[10 Lagrange]]
