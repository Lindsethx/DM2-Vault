---
tags: [quiz, delprøve]
aliases: [Delprøve 4, Test 4, Quiz 4, Delprøve4]
---
# Delprøve 4 (Test 4) – snarveier og fasit

[[00 Hjem|← Hjem]] · [[00 Quiz-oversikt|Quiz-oversikt]] · [[00 Delprøve 3]]

> [!info] Fakta om prøven
> - **Tema 10–12:** [[10 Lagrange|Lagrange/RSA]], [[11 Kodeteori|Kodeteori]], [[12 Gruppekoder|Gruppekoder]]
> - 30 min, **3 oppgaver à 1 poeng** + signeringskode (Q4)
> - Bygd på 10 forsøk som medstudenter har lastet opp. Oppgavene trekkes fra **samme pool hver gang** – se oppslagstabellene.

## Oversikt: hvilke oppgaver kommer?

| Plass | Variant | Raskeste vei | Hopp til |
| --- | --- | --- | --- |
| **Q1** | RSA: kryss av gyldige nøkkelpar | 4-stegs filter + oppslagstabell | [[#Q1a – RSA: hvilke nøkkelpar er gyldige]] |
| **Q1** | RSA: knekk svak nøkkel, dekrypter | faktoriser ned fra √n → Euklid-tabell → kalkulator | [[#Q1b – RSA: knekk Bobs nøkkel]] |
| **Q2** | Hamming-avstand min/max av 4 strenger | 6 par, avstandsrutenett | [[#Q2a – Hamming min og max]] |
| **Q2** | Binær symmetrisk kanal, sannsynligheter | ferdige formler for n = 7 | [[#Q2b – Støyende kanal (BSC)]] |
| **Q3** | G (3×5): d_min, kodeord, ikke-kodeord | **regel: d_min = 1 hvis en A-rad er 00, ellers 2** | [[#Q3a – G gitt: d_min, kodeord, ikke-kodeord]] |
| **Q3** | Likninger: maks antall oppdagbare feil | samme regel, svar = d_min − 1 | [[#Q3b – Likninger: oppdage feil]] |
| **Q3** | Likninger: finn G, H og syndrom | les rett av likningene | [[#Q3c – Likninger: G, H og syndrom]] |
| **Q3** | G (4×8): syndrom, feilmønster, kodeord | «regn paritet på nytt, sammenlign» + oppslagsrad | [[#Q3d – Syndromdekoding med 4×8 G]] |

---

## Q1a – RSA: hvilke nøkkelpar er gyldige

Du får 6 forslag `(x, y, p, q, n)` + «None of the above». Kjør filteret **i denne rekkefølgen** (raskest først):

| Steg | Sjekk | Ugyldig hvis |
| --- | --- | --- |
| 1 | Er **x partall**? | ja → ✗ (φ er alltid partall, så gcd(x, φ) ≥ 2) |
| 2 | Er **p eller q** delelig med 3, 5, 7, 11 eller 13? | ja → ✗ |
| 3 | ~~p·q = n?~~ **Hopp over:** stemte i alle 24 forslag | – |
| 4 | Produktkalkulatoren: Factor1 = x, Factor2 = y, Modulus = **(p−1)(q−1)** | resultat ≠ 1 → ✗ |

Overlever alle fire → ✓. Ingen overlever → «None of the above».

> [!warning] Steg 2 kan ikke hoppes over
> For de falske primtallene (f.eks. p = 7579 = 11·13·53) gir steg 4 **likevel 1**. Det var det som felte forsøket på 33 %.

> [!tip] Delbarhetsregler (det er disse fellene som har dukket opp)
> - **3:** tverrsum delelig med 3 (7239 → 21 ✗, 3921 → 15 ✗, 3879 → 27 ✗, 2709 → 18 ✗)
> - **5:** slutter på 0 eller 5 (5335 ✗)
> - **7:** Casio `7231÷7` → 1033 (heltall ✗)
> - **11:** alternerende tverrsum: 7579 → 7−5+7−9 = 0 ✗, 7249 → 7−2+4−9 = 0 ✗
> - Usikker? Casio TABLE: `Y1 = MOD(p, X)`, X = 2…90. Ser du en **0**, er p ikke primtall.

### Oppslagstabell – alle forslag som har dukket opp

Finner du raden her, trenger du ikke regne. Sortert på x.

| x | y | p | q | n | Svar | Hvorfor |
| --- | --- | --- | --- | --- | --- | --- |
| 682183 | 22904887 | 6163 | 4217 | 25989371 | ✅ | |
| 2124966 | 1889417 | 5477 | 2437 | 13347449 | ❌ | x partall |
| 2497423 | 16962307 | 7231 | 2687 | 19429697 | ❌ | 7231 = 7·1033 |
| 2846781 | 2055541 | 2709 | 2861 | 7750449 | ❌ | 2709 delelig med 3 |
| 3008046 | 2067287 | 3881 | 2549 | 9892669 | ❌ | x partall |
| 3872401 | 5158441 | 7247 | 4261 | 30879467 | ✅ | |
| 3975723 | 862787 | 7901 | 3209 | 25354309 | ✅ | |
| 6058577 | 8054977 | 5303 | 6473 | 34326319 | ✅ | |
| 7637383 | 15705847 | 3921 | 5531 | 21687051 | ❌ | 3921 delelig med 3 |
| 8000356 | 277063 | 4177 | 3851 | 16085627 | ❌ | x partall |
| 9017582 | 3606439 | 6673 | 4093 | 27312589 | ❌ | x partall |
| 12903033 | 3215451 | 6113 | 2437 | 14897381 | ❌ | x·y mod φ = 3 |
| 14024123 | 3588467 | 3879 | 6529 | 25325991 | ❌ | 3879 delelig med 3 |
| 14907077 | 8920973 | 7177 | 2843 | 20404211 | ✅ | |
| 17570399 | 30362099 | 7451 | 6451 | 48066401 | ✅ | |
| 21226837 | 3434893 | 5119 | 5563 | 28476997 | ✅ | |
| 21749249 | 17859389 | 5335 | 6571 | 35056285 | ❌ | 5335 slutter på 5 |
| 23095092 | 2157127 | 7027 | 3917 | 27524759 | ❌ | x partall |
| 26924209 | 43485577 | 7239 | 7789 | 56384571 | ❌ | 7239 delelig med 3 |
| 35131943 | 15273131 | 7579 | 7583 | 57471557 | ❌ | 7579 = 11·13·53 |
| 35519203 | 9772867 | 5471 | 7351 | 40217321 | ✅ | |
| 36661763 | 31000091 | 5783 | 6553 | 37895999 | ✅ | |
| 36784094 | 14173807 | 6833 | 6823 | 46621559 | ❌ | x partall |
| 42185665 | 31377985 | 7249 | 6329 | 45878921 | ❌ | 7249 = 11·659 |

> [!note] Mønster
> Typisk 2 gyldige av 6. Alle ugyldige har vært enten **x partall**, **falskt primtall** eller **feil y**. p·q = n stemte i alle 24, så den sjekken kan droppes.

---

## Q1b – RSA: knekk Bobs nøkkel

> [!abstract] Hele oppgaven på 5 linjer
> 1. Finn **p** og **q** så p · q = n
> 2. **φ = (p−1)(q−1)**
> 3. **y** = tallet som gir x · y mod φ = 1 (Euklid-tabellen under)
> 4. **m** = kalkulator: Base = M, Exponent = **y**, Modulus = **n**
> 5. Sjekk: Base = m, Exponent = **x**, Modulus = n → skal gi **M**

Under er hvert steg løst på en ekte prøveoppgave (den fikk 0 poeng i forsøket fordi y ble satt lik φ):

> **(n, x) = (2183, 2039)**, kryptert melding **M = 1027**

---

### Steg 1 – Finn p og q

1. Regn ut √n på Casio: `√2183` → **46.7**
2. Gå til primtallslista i oppgaven. Start på det største primtallet **under** 46.7 og gå nedover.
3. Del n på hvert primtall. Første gang du får et **heltall**, er du ferdig.

| Casio | Resultat | |
| --- | --- | --- |
| `2183÷43` | 50.77 | ikke heltall |
| `2183÷41` | 53.24 | ikke heltall |
| `2183÷37` | **59** | ✓ |

**p = 37, q = 59**

---

### Steg 2 – Regn ut φ

φ = (p − 1)(q − 1) = 36 · 58 = **2088**

> [!warning] φ er IKKE svaret på a)
> Forsøket svarte y = 2088. Det er φ, ikke y. Du trenger φ bare som hjelpetall i steg 3.

---

### Steg 3 – Finn y med Euklid-tabellen

**Tabellen har tre kolonner: r, q og t.** De to første radene skriver du alltid slik:

| | r | q | t |
| --- | --- | --- | --- |
| Rad 1 | **φ** | | **0** |
| Rad 2 | **x** | | **1** |

**Hver ny rad lages av de to radene rett over den.** Kall dem «to opp» og «én opp»:

- **q** (skrives på raden «én opp») = r(to opp) **Int÷** r(én opp)
- **ny r** = r(to opp) **Rmdr** r(én opp)
- **ny t** = t(to opp) **−** q · t(én opp)

Stopp når **r = 1**. Da er **y = t** på den raden. Er t negativ, legger du til φ.

> [!casio] Int÷ og Rmdr på fx-CG50
> RUN-MAT → **OPTN** → **CALC** → `Int÷` (heltallsdel) og `Rmdr` (rest).
> Eksempel: `2088 Int÷ 2039` → 1, `2088 Rmdr 2039` → 49.

**Utfylt for x = 2039, φ = 2088:**

| Rad | r | q | t | Slik fikk du t |
| --- | --- | --- | --- | --- |
| 1 | 2088 | | 0 | start |
| 2 | 2039 | **1** | 1 | start |
| 3 | 49 | **41** | −1 | 0 − **1**·1 |
| 4 | 30 | **1** | 42 | 1 − **41**·(−1) |
| 5 | 19 | **1** | −43 | −1 − **1**·42 |
| 6 | 11 | **1** | 85 | 42 − **1**·(−43) |
| 7 | 8 | **1** | −128 | −43 − **1**·85 |
| 8 | 3 | **2** | 213 | 85 − **1**·(−128) |
| 9 | 2 | **1** | −554 | −128 − **2**·213 |
| 10 | **1** | | **767** | 213 − **1**·(−554) |

Slik leser du rad 3: q på rad 2 er `2088 Int÷ 2039` = **1**. Ny r er `2088 Rmdr 2039` = **49**. Ny t er t(rad 1) − q · t(rad 2) = 0 − 1 · 1 = **−1**.

r = 1 på rad 10, så **y = 767**. (Positiv, så du trenger ikke legge til φ.)

> [!check] Sjekk y på Casio (tallene er små nok her)
> `MOD(2039×767, 2088)` → **1** ✓
> Får du ikke 1, har du regnet feil i tabellen.

---

### Steg 4 – Dekrypter

Kalkulatoren i oppgaven: **Base = 1027** (M), **Exponent = 767** (y), **Modulus = 2183** (n) → **m = 1658**

> [!warning] Modulus er n, ikke φ
> φ bruker du bare i steg 3. Både kryptering og dekryptering skjer mod **n**.

---

### Steg 5 – Kontroller (gjør det alltid, det tar 10 sekunder)

Base = **1658** (m), Exponent = **2039** (x), Modulus = **2183** (n) → **1027** = M ✓

Får du M tilbake, er både y og m riktige.

**Svar: y = 767, m = 1658**

---

### Øv selv (fasit i boksene)

Gjør hele oppskriften på hver av disse før du åpner fasiten.

**Øving 1:** (n, x) = (1121, 115), M = 448

> [!success]- Fasit øving 1
> √1121 ≈ 33.5 → 31, 29, 23, **19** → 1121 = 19 · 59
> φ = 18 · 58 = 1044
>
> | r | q | t |
> | --- | --- | --- |
> | 1044 | | 0 |
> | 115 | 9 | 1 |
> | 9 | 12 | −9 |
> | 7 | 1 | 109 |
> | 2 | 3 | −118 |
> | 1 | | 463 |
>
> **y = 463**, m = 448^463 mod 1121 = **676**. Sjekk: 676^115 mod 1121 = 448 ✓

**Øving 2:** (n, x) = (1961, 1379), M = 41

> [!success]- Fasit øving 2
> √1961 ≈ 44.3 → 43, 41, **37** → 1961 = 37 · 53
> φ = 36 · 52 = 1872
>
> | r | q | t |
> | --- | --- | --- |
> | 1872 | | 0 |
> | 1379 | 1 | 1 |
> | 493 | 2 | −1 |
> | 393 | 1 | 3 |
> | 100 | 3 | −4 |
> | 93 | 1 | 15 |
> | 7 | 13 | −19 |
> | 2 | 3 | 262 |
> | 1 | | −805 |
>
> t = −805 er negativ → y = −805 + 1872 = **1067**. m = 41^1067 mod 1961 = **913**. Sjekk: 913^1379 mod 1961 = 41 ✓

**Øving 3:** (n, x) = (3953, 2503), M = 322

> [!success]- Fasit øving 3
> √3953 ≈ 62.9 → 61, **59** → 3953 = 59 · 67
> φ = 58 · 66 = 3828
>
> | r | q | t |
> | --- | --- | --- |
> | 3828 | | 0 |
> | 2503 | 1 | 1 |
> | 1325 | 1 | −1 |
> | 1178 | 1 | 2 |
> | 147 | 8 | −3 |
> | 2 | 73 | 26 |
> | 1 | | −1901 |
>
> t = −1901 → y = −1901 + 3828 = **1927**. m = 322^1927 mod 3953 = **1819**. Sjekk: 1819^2503 mod 3953 = 322 ✓

---

### Alternativ: Casio-program INV (sparer steg 3)

Skriv det inn i kveld og test det på øvingene over. Virker det, gir det y direkte.

MENU → **Program** → NEW → navn `INV`:
```
"X"?→X
"PHI"?→M
M→A
X→B
0→C
1→D
While B≠0
Int(A÷B)→Q
A-Q×B→R
B→A
R→B
C-Q×D→T
D→C
T→D
WhileEnd
If C<0
Then C+M→C
IfEnd
C◢
```
Kjør: X = 2039, PHI = 2088 → **767**.
(`?` og `◢` ligger under SHIFT VARS (PRGM). `While` og `If` ligger under COMMAND.)

## Q2a – Hamming min og max

**Hamming-avstand = antall plasser der to strenger har ulikt siffer.** Du sammenligner alle par og finner minste og største avstand.

Eksempel fra en tidligere prøve: `[000100, 001010, 011010, 001000]`

### Steg 1 – Gi strengene navn
- A = `000100`
- B = `001010`
- C = `011010`
- D = `001000`

4 strenger gir alltid **6 par**: AB, AC, AD, BC, BD, CD.

### Steg 2 – Sammenlign hvert par
Skriv de to strengene **rett over hverandre** og sett `^` under hver posisjon der sifrene er ulike. Tell `^`-ene.

```
A 000100        A 000100        A 000100
B 001010        C 011010        D 001000
    ^^^            ^^^^            ^^
  AB = 3          AC = 4          AD = 2

B 001010        B 001010        C 011010
C 011010        D 001000        D 001000
   ^                 ^             ^  ^
  BC = 1          BD = 1          CD = 2
```

### Steg 3 – Plukk ut minst og størst
Avstandene er 3, 4, 2, 1, 1 og 2.
- **l_min = 1**
- **l_max = 4**

> [!tip] Triks for å gå fortere
> - **Let etter nesten-like strenger først.** B og C er like bortsett fra ett siffer, så du vet med en gang at l_min = 1. Lavere enn 1 kan det ikke bli, fordi strengene er forskjellige.
> - **Til l_max:** sammenlign strengene som ser mest forskjellige ut. Her har A en 1 der ingen andre har det, og C har flest 1-ere, så AC er et godt første forsøk.
> - **Kontroller med antall 1-ere:** avstanden er alltid minst forskjellen i antall 1-ere. A har én 1-er og C har tre, så AC er minst 2.
> - Er en av strengene `000000`, er avstanden til den bare antall 1-ere i den andre strengen.

> [!casio] Kalkulator
> `dm4.py` → valg **4**. Skriv strengene én og én, og trykk tom EXE når du er ferdig.

### Fasit fra tidligere forsøk

| Mengde | l_min | l_max |
| --- | --- | --- |
| 000111, 000011, 100101, 010011 | 1 | 4 |
| 000100, 001010, 011010, 001000 | 1 | 4 |
| 110101, 010101, 001110, 001100 | 1 | 5 |
| 110010, 011110, 001001, 000000 | 2 | 5 |
| 001010, 110010, 110000, 010001 | 1 | 4 |
| 101010, 011001, 001001, 100100 | 1 | 5 |

---

## Q2b – Støyende kanal (BSC)

Hver bit kommer enten riktig eller feil frem, og bitene er uavhengige av hverandre. Derfor **ganger du sannsynlighetene for hver bit**.

Eksempel fra en tidligere prøve: p = 0.134, w = `0101110`, r = `0101010`

### Steg 0 – Skriv opp de to tallene du trenger
- **p = 0.134** er sannsynligheten for at én bit blir **feil**.
- **s = 1 − p = 0.866** er sannsynligheten for at én bit kommer **riktig** frem.
- **n = 7** er antall bit i w (tell sifrene i 0101110).

### a) Ingen feil
Alle 7 bitene må komme riktig frem:

```
s · s · s · s · s · s · s = s⁷
0.866⁷ = 0.3653  →  0.365
```

### b) Høyst 1 feil
«Høyst 1» betyr **0 feil ELLER 1 feil**, så du legger sammen de to.

- **0 feil:** s⁷ (som i a).
- **1 feil:** én bit er feil (p), de 6 andre er riktige (s⁶), og feilen kan sitte på **7** forskjellige plasser. Det gir 7 · p · s⁶.

```
s⁷ + 7·p·s⁶  =  s⁶ · (s + 7p)  =  s⁶ · (1 + 6p)
0.866⁶ · (1 + 6·0.134) = 0.4218 · 1.804 = 0.7609  →  0.761
```

Du kan bruke kortformen **s⁶ · (1 + 6p)** rett, så slipper du å regne to ledd.

### c) Sende w og motta en bestemt r
Nå vet du **nøyaktig hvilke** bit som er feil. Tell hvor mange plasser w og r er ulike, akkurat som i [[#Q2a – Hamming min og max|Hamming-oppgaven]]:

```
w 0101110
r 0101010
      ^
d = 1
```

1 bit er feil (p) og 6 er riktige (s⁶):

```
p¹ · s⁶ = 0.134 · 0.4218 = 0.0565  →  0.057
```

> [!warning] Fellene
> - **c): ikke gang med 7.** Plassen til feilen er bestemt av r, så det finnes bare én måte det kan skje på.
> - **«At most 2» = 0 + 1 + 2 feil.** Ett forsøk tok bare med 2-feil-leddet og svarte 0.117 i stedet for **0.977**.
> - **Rund av til 3 desimaler bare helt til slutt.**

### Hele oppskriften

| Spørsmål | Formel |
| --- | --- |
| Ingen feil | s⁷ |
| Høyst 1 feil | s⁶ · (1 + 6p) |
| Høyst 2 feil | s⁵ · (1 + 5p + 15p²) |
| Bestemt r | pᵈ · s⁷⁻ᵈ (d = antall ulike plasser) |

> [!casio] Kalkulator
> `dm4.py` → valg **3**. Skriv p, w og r. Du får ingen feil, høyst 1/2/3 feil og P(motta r).

### Fasit fra tidligere forsøk

| p | a) ingen feil | b) høyst k feil | d i c) | c) bestemt r |
| --- | --- | --- | --- | --- |
| 0.051 | 0.693 | k=1: 0.954 | 1 | 0.037 |
| 0.096 | 0.493 | k=2: **0.977** | 2 | 0.006 |
| 0.133 | 0.368 | k=1: 0.764 | 2 | 0.009 |
| 0.134 | 0.365 | k=1: 0.761 | 1 | 0.057 |

---

## Q3a – G gitt: d_min, kodeord, ikke-kodeord

G er alltid på formen **[ I₃ | A ]** (3×5). A = de **to siste kolonnene**.

> [!tip] Den ene regelen (gjelder for alle 3×5-koder)
> - **Har en rad i A bare nuller (`00`)?** → **d_min = 1**
> - **Ellers** → **d_min = 2**
>
> En binær [5,3]-kode kan aldri ha d_min ≥ 3, så det er bare to mulige svar. Du trenger ikke liste opp de 7 kodeordene.

**b) Ikke-null kodeord:** skriv av **første rad i G**. Ferdig.

**c) Ikke-kodeord:** svar **`00001`**. Fungerer alltid: et kodeord som starter med `000` må være `00000`.

> [!warning] Lengden!
> Kodeord og ikke-kodeord har lengde **n = 5** (antall kolonner i G). Et forsøk svarte med 7 bit og fikk 0 på hele oppgaven.

| G (rader) | A-rader | d_min |
| --- | --- | --- |
| 10001 / 01011 / 00110 | 01, 11, 10 | 2 |
| 10010 / 01001 / 00100 | 10, 01, **00** | 1 |
| 10000 / 01001 / 00110 | **00**, 01, 10 | 1 |
| 10011 / 01010 / 00101 | 11, 10, 01 | 2 |

---

## Q3b – Likninger: oppdage feil

Eks: `w4 = w1`, `w5 = w3 + w1`. Spørsmål: *maks antall bitfeil koden alltid oppdager*.

1. Se hvilke av w1, w2, w3 som **aldri** står på høyre side.
2. Finnes det en slik (her: **w2**)? → A-raden er `00` → d_min = 1 → svar **0**.
3. Alle tre brukes? → d_min = 2 → svar **1**.

Svar = **d_min − 1**. (Rette feil: ⌊(d_min − 1)/2⌋ = 0 for begge.)

| Likninger | ubrukt w | d_min | oppdager |
| --- | --- | --- | --- |
| w4 = w1, w5 = w3 + w1 | w2 | 1 | **0** |
| w4 = w3, w5 = w2 + w1 | – | 2 | **1** |

Kodeord: velg w = `001` og regn ut w4, w5. Ikke-kodeord: **`00001`**.

---

## Q3c – Likninger: G, H og syndrom

Eks: `w4 = 0`, `w5 = w3`.

### G (3×5): les **kolonnevis** av likningene
Venstre del = I₃. Kolonne 4 har 1 i rad i hvis wᵢ står i formelen for w4. Kolonne 5 tilsvarende.
```
1 0 0 0 0
0 1 0 0 0
0 0 1 0 1
```
(`w4 = 0` → kolonne 4 er bare nuller. `w5 = w3` → 1 i rad 3.)

### H (2×5): **én rad per likning**
Skriv likningen som «alt på én side = 0». Sett 1 på hver w som er med, **inkludert paritetsbiten selv**.
- `w4 = 0` → bare w4 → `0 0 0 1 0`
- `w5 = w3` → w3 + w5 → `0 0 1 0 1`
```
0 0 0 1 0
0 0 1 0 1
```

> [!warning] Feilen fra forsøket på 77 %
> H har **2 rader** (n − k) og **5 kolonner**. Raden for w5 = w3 er `00101`, ikke `10001`. Du må ha 1 der **w3** står (posisjon 3) og der **w5** står (posisjon 5).

### Syndrom av r: sjekk hver likning på r
For hver likning: regn ut høyre side med r sine bit, sammenlign med r sin paritetsbit. **Stemmer → 0, stemmer ikke → 1.**

> [!example] r = 10111 med `w4 = 0`, `w5 = w3`
> - Likning 1: w4 skal være 0, men r₄ = 1 → **1**
> - Likning 2: w5 skal være r₃ = 1, og r₅ = 1 → **0**
> - Syndrom = **10**

> [!example] Fasit: `w4 = 0`, `w5 = w2`, r = 11100
> G = `10000 / 01001 / 00100`, H = `00010 / 01001`, syndrom = **01**

**Svarformat:** matriser med mellomrom mellom tall og linjeskift mellom rader. Syndrom som bitstreng.

---

## Q3d – Syndromdekoding med 4×8 G

G = [ I₄ | A ] (4×8). Gitt mottatt r (8 bit). Finn syndrom (4 bit), feilmønster e (8 bit), kodeord c (8 bit).

### Steg 1 – Lag oppslagsraden (gjør dette før du ser på r)
Under hver bitposisjon skriver du hva syndromet blir hvis **den** biten er feil:

| bit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| syndrom | A-rad 1 | A-rad 2 | A-rad 3 | A-rad 4 | 1000 | 0100 | 0010 | 0001 |

(A-rad i = de 4 siste tallene i rad i av G.)

### Steg 2 – Syndrom = «regn paritet på nytt, sammenlign»
1. Del r i info (4 første) og paritet (4 siste).
2. **XOR** sammen A-radene der info-biten er 1.
3. **XOR** med de 4 mottatte paritetsbitene → syndrom.

### Steg 3 – Slå opp
- Syndrom `0000` → ingen feil, e = `00000000`, c = r.
- Ellers: finn syndromet i oppslagsraden → **den biten** er feil. e har 1 der, c = r med den biten snudd.

> [!example] G-rader `10001011 / 01000011 / 00101101 / 00011001`, r = `11110001`
> A-rader: 1011, 0011, 1101, 1001. Info 1111 → alle fire: 1011 ⊕ 0011 ⊕ 1101 ⊕ 1001 = 1100.
> ⊕ paritet 0001 → syndrom **1101** = A-rad 3 → **bit 3**.
> e = **00100000**, c = **11010001** ✓ (100 %-forsøket)

> [!warning] Feilene fra tidligere forsøk
> - **Syndromet stemte, men feil bit:** syndrom 1110 = A-rad **4** → bit 4 er feil (e = `00010000`). Forsøket gjettet bit 8. Slå **alltid** opp i raden.
> - **Feil lengder:** syndrom har **4** bit, e og c har **8** bit. Et forsøk svarte med 8-bit syndrom og 4-bit c → 0 poeng.

| r | A-rader | syndrom | feil i bit | e | c |
| --- | --- | --- | --- | --- | --- |
| 11110001 | 1011, 0011, 1101, 1001 | 1101 | 3 | 00100000 | 11010001 |
| 01110110 | 1001, 1011, 1101, 1110 | 1110 | 4 | 00010000 | 01100110 |
| 10111110 | 1110, 0101, 1001, 1011 | 0010 | 7 | 00000010 | 10111100 |

---

## Rekkefølge på prøven (30 min)

1. **Q2** først (2–4 min). Hamming eller BSC er nesten gratis med formlene over.
2. **Q3** (5–8 min). Lag oppslagsraden / bruk d_min-regelen.
3. **Q1** til slutt (resten av tiden). Gyldige nøkler: filter + oppslagstabell. Knekk: Euklid-tabell eller `INV`-programmet, og **sjekk alltid med m^x mod n = M**.
4. Husk signeringskoden (Q4), ellers teller ikke prøven.

Relaterte notater: [[Oppskrift – RSA]] · [[Oppskrift – Invers i Pn]] · [[Oppskrift – Feilsannsynlighet]] · [[Oppskrift – Kodeord og d_min]] · [[Oppskrift – Paritetsmatrise og syndrom]] · [[00 Casio-guide]]
