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
| 3 | Stemmer **p·q = n**? (sjekk siste siffer først) | nei → ✗ |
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
> Typisk 2 gyldige av 6. Alle ugyldige har vært enten **x partall**, **falskt primtall** eller **feil y**. p·q ≠ n har aldri dukket opp, men sjekk det likevel.

---

## Q1b – RSA: knekk Bobs nøkkel

Gitt `(n, x)` med lite n (< 6400) og en kryptert melding M.

### Steg 1 – Faktoriser n: start ved √n og gå **nedover** i primtallslista
p og q ligger nesten alltid nær hverandre, så du treffer etter 2–4 forsøk.

| n | √n | prøv | p · q |
| --- | --- | --- | --- |
| 1121 | 33.5 | 31, 29, 23, **19** | 19 · 59 |
| 1961 | 44.3 | 43, 41, **37** | 37 · 53 |
| 2183 | 46.7 | 43, 41, **37** | 37 · 59 |
| 3953 | 62.9 | 61, **59** | 59 · 67 |

Casio: `1961÷43` → ikke heltall, `1961÷41` → ikke heltall, `1961÷37` → **53** ✓

### Steg 2 – φ = (p−1)(q−1)

### Steg 3 – y = x⁻¹ mod φ med **Euklid-tabellen i én runde**
Ingen tilbakesubstitusjon. Tre kolonner: rest r, kvotient q, og t.

- Start: r = φ, x  t = 0, 1
- Hver ny rad: **q = r_forrige ÷ r (heltallsdel)**, ny r = rest, **ny t = t_forrige − q · t**
- Når r = 1: **y = t** (legg til φ hvis t er negativ)

> [!example] n = 1961, x = 1379 → φ = 36 · 52 = 1872
>
> | r | q | t |
> | --- | --- | --- |
> | 1872 | | 0 |
> | 1379 | 1 | 1 |
> | 493 | 2 | 0 − 1·1 = **−1** |
> | 393 | 1 | 1 − 2·(−1) = **3** |
> | 100 | 3 | −1 − 1·3 = **−4** |
> | 93 | 1 | 3 − 3·(−4) = **15** |
> | 7 | 13 | −4 − 1·15 = **−19** |
> | 2 | 3 | 15 − 13·(−19) = **262** |
> | 1 | | −19 − 3·262 = **−805** |
>
> y = −805 + 1872 = **1067**. Sjekk: `MOD(1379×1067, 1872)` = 1 ✓

> [!casio] Casio-program INV (skriv det inn i kveld, test det på eksempelet over)
> MENU → PRGM → NEW → navn `INV`:
> ```
> "X"?→X
> "PHI"?→M
> M→A
> X→B
> 0→C
> 1→D
> While B≠0
> Int(A÷B)→Q
> A-Q×B→R
> B→A
> R→B
> C-Q×D→T
> D→C
> T→D
> WhileEnd
> If C<0
> Then C+M→C
> IfEnd
> C◢
> ```
> Kjør: X = 1379, PHI = 1872 → **1067**. (`?` og `◢` ligger under PRGM-menyen, SHIFT VARS. `While`/`If` under COM.)

### Steg 4 – Dekrypter med kalkulatoren i oppgaven
Base = M, Exponent = y, Modulus = n → **m**.

### Steg 5 – Sjekk (10 sekunder, gjør det alltid)
Base = m, Exponent = **x**, Modulus = n → skal gi **M** tilbake. Gjør den ikke det, er y feil.

### Fasit fra tidligere forsøk

| (n, x) | p · q | φ | y | M | m |
| --- | --- | --- | --- | --- | --- |
| (1121, 115) | 19 · 59 | 1044 | 463 | 448 | 676 |
| (1961, 1379) | 37 · 53 | 1872 | 1067 | 41 | 913 |
| (2183, 2039) | 37 · 59 | 2088 | 767 | 1027 | 1658 |
| (3953, 2503) | 59 · 67 | 3828 | 1927 | 322 | 1819 |

> [!warning] Feller fra tidligere forsøk
> - **y er IKKE φ.** Ett forsøk svarte y = 2088, som er φ. y er den *inverse* av x mod φ.
> - Riktig y, men feil m → du brukte modulus φ i stedet for **n** i dekrypteringen.

---

## Q2a – Hamming min og max

4 strenger → **6 par**. Lag et rutenett og fyll bare øvre halvdel:

| | B | C | D |
| --- | --- | --- | --- |
| **A** | d(A,B) | d(A,C) | d(A,D) |
| **B** | | d(B,C) | d(B,D) |
| **C** | | | d(C,D) |

Tell posisjoner der bitene er ulike. Svar: minste og største tall i rutenettet.

> [!tip] Snarveier
> - **Se etter nesten-like strenger først.** Skiller to seg med 1 bit, er l_min = 1. Det var svaret i 5 av 6 tidligere forsøk.
> - Er en av strengene `000000`: avstanden til den er bare antall 1-ere.
> - l_max: sammenlign de to strengene som ser mest «motsatte» ut.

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

Bitfeil-sannsynlighet p, streng w med **n = 7** bit (har alltid vært 7). Sett **s = 1 − p**.

| Spørsmål | Formel (n = 7) |
| --- | --- |
| a) ingen feil | **s⁷** |
| b) høyst 1 feil | **s⁶ · (1 + 6p)** |
| b) høyst 2 feil | **s⁵ · (1 + 5p + 15p²)** |
| c) sende w, motta en *bestemt* r | **pᵈ · s⁷⁻ᵈ** der d = antall bit der w og r er ulike |

> [!warning] Fellene
> - «**At most** 2» = 0 **+** 1 **+** 2 feil. Ett forsøk ga bare 2-feil-leddet (0.117 i stedet for **0.977**).
> - c) er **ikke** binomisk: ingen C(7,d)-faktor, fordi feilene sitter på bestemte plasser.
> - Rund av til **3 desimaler** helt til slutt.

> [!casio] Casio
> STAT → DIST → BINOMIAL → **Bcd** (kumulativ): x = 1 eller 2, Numtrial = 7, p = p → «høyst x feil».
> **Bpd** med x = 0 → «ingen feil».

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
