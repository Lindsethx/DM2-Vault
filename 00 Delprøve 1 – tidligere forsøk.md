---
tags: [quiz, delprøve]
aliases: [Tidligere forsøk delprøve 1, Test 1 attempts]
---
# Delprøve 1 – tidligere forsøk

[[00 Delprøve 1|← Delprøve 1]] · [[00 Hjem|Hjem]]

> [!info] Kilde
> Notatene under er hentet fra PDF-ene i mappa `Ingeniørstudie/DM2/Delprøve1` (forsøk fra 2025 og 2026). Oppgavene varierer mellom forsøkene, men typene går igjen – se [[00 Delprøve 1]].

## Oversikt

| Forsøk | Dato | Tid | Score | Oppgave 1 | Oppgave 2 | Oppgave 3 |
|---|---|---|---|---|---|---|
| 100 % | 09.10.25 | 8 m 51 s | 3,00 | multipler ∪/∩ | gcd/lcm | strenger fra grammatikk |
| 100 % | 25.09.25 | 16 m 50 s | 3,00 | kvantorer | gcd/lcm (552, 324) | derivasjon `h:w!w:t` |
| 100 % | 23.10.25 | 21 m 50 s | 3,00 | sannhetstabell $r\land(p\lor(q\Rightarrow q))$ | gcd/lcm (384, 108) | derivasjon `k+n+q*q` |
| 100 % | 11.09.26 | 28 m 21 s | 3,00 | kontraposisjon | tallbaser | strenger fra grammatikk |
| 93 % | 30.10.25 | 28 m 04 s | 2,80 | sannhetstabell | primtallsfaktorisering | EBNF → 4-tuppel |
| 93 % | 25.09.25 | 10 m 01 s | 2,80 | mengder ∈/⊆ | gcd/lcm (408, 576) | EBNF → 4-tuppel |
| 87 % | 11.09.26 | 24 m 16 s | 2,60 | multipler ∪/∩ | rekursive følger | tvetydighet per startsymbol |
| 83 % | 11.09.26 | 24 m 21 s | 2,50 | kvantorer (potens av 3) | rekursive følger | presedens |
| 80 % | 11.09.26 | 27 m 07 s | 2,40 | kontraposisjon | divisjon med rest | EBNF → 4-tuppel |
| 71 % | 11.09.26 | 16 m 37 s | 2,13 | sannhetstabell | rekursiv $f$ | presedens |
| 50 % | 11.09.26 | 24 m 10 s | 1,50 | kvantorer | gcd/lcm (312, 540) | presedens |
| 44 % | 11.09.26 | 26 m 12 s | 1,33 | gyldige konklusjoner | rekursive følger | derivasjon (tomt svar) |

**Mønster:** oppgave 1 er logikk/mengder, oppgave 2 er tall (gcd/lcm, baser, divisjon, rekursjon), oppgave 3 er grammatikk (derivasjon, EBNF-tuppel, tvetydighet, hvilke strenger).

---

## Hva gikk galt – og hva som er riktig

### Presedens-oppgavene (0,25 / 0,50 / 0,75)
Den svakeste typen i forsøkene. Tre av fire poeng gikk tapt på:
- **$x/x/x$** ble besvart med `und` eller `9` – riktig er **0** (heltallsdivisjon, venstre-assosiativ: $(9/9)/9 = 1/9 = 0$).
- **Kjeder med lav-presedens `*`**: når `*` har lavest presedens, deles uttrykket rundt `*`: $3+2*13+3 = (3+2)*(13+3) = 80$.
- **Høyre-assosiativ `-`**: $10-5-3 = 10-(5-3) = 8$, ikke $2$.

Full fasit for alle tre variantene ligger i [[00 Delprøve 1#11. Egendefinert presedens]].

### Gyldige konklusjoner (0,33)
Bare $\neg r$ ble krysset av. Riktig svar var **tre** utsagn: $\neg r$, $r\Rightarrow v$ og $\neg v\Rightarrow r$ – de to siste er sanne fordi venstresiden er usann.

### Kvantorer (0,00 og 0,75)
- 0,00-forsøket krysset ingenting / feil. Husk: har venstresiden ingen $x$ som oppfyller den, er utsagnet **sant**.
- 0,75-forsøket krysset av $\exists y\forall x\ldots\Rightarrow(p(y)\land x=y)$, som er **usann** – én $y$ kan ikke være lik alle $x$.

### EBNF → 4-tuppel (0,40 / 0,80)
Tapte poeng på format, ikke på forståelse:
- manglende anførselstegn (`["Cod", ["inn", Ape]]`)
- høyreside som ikke er liste (`["X3", "gym"]`)
- glemt X-ikke-terminal for den andre `[ ]`-en, eller glemt å legge X-ene i `Nonterminals`
- i 0,40-forsøket ble Rules-feltet stående **tomt** – skriv alltid noe, det gir delpoeng

### Sannhetstabell (0,88)
$r\Rightarrow(q\lor(p\land p))$: alle rader ble besvart med True. Raden $p$=F, $q$=F, $r$=T er **False**.

### Derivasjon (0,00)
Feltet ble levert tomt på `r + x * w + m` med `I→T|I*I`, `T→O|O+T`, `O→r|m|d|w|e|x|ε`. Selv en delvis derivasjon gir delpoeng. Start med toppstrukturen `*`:
`I >> I*I >> T*I >> O+T*I >> r+T*I >> r+O*I >> r+x*I >> r+x*T >> r+x*O+T >> r+x*w+T >> r+x*w+O >> r+x*w+m`

### Tvetydighet (0,60)
$F$ og $E$ ble besvart med False. Riktig: **alle fem True** – $E\to h\mid hE[h]\mid\varepsilon$ er tvetydig allerede for strengen `h`, og tvetydigheten arves oppover.

---

## Oppgaver som ble løst riktig (fasit til gjenbruk)

| Oppgave | Svar |
|---|---|
| $\{5n\}\cup\{10n\}$, $\{24n\}\cup\{6n\}$, $\{2n\}\cap\{8n\}$, $\{18n\}\cap\{45n\}$ | $\{5n\}$, $\{6n\}$, $\{8n\}$, $\{90n\}$ |
| gcd/lcm (312, 540) · (552, 324) · (384, 108) · (408, 576) | 12/14040 · 12/14904 · 12/3456 · 24/9792 |
| Primtallsfaktorisering | `2^3 * 13^1`, `2^1*3^2*5^2`, `827^1` |
| $2842$ i base 5 og 22, $1011001101_2$ i base 15 | `42332` [2842,568,113,22,4,0] · `5J4` [2842,129,5,0] · `32C` [717,47,3,0] |
| Divisjon med rest | 2910/114 = 25 r 60 · −2397/156 = −16 r 99 · 3006/141 = 21 r 45 · 1730/102 = 16 r 98 |
| $f(0)=5$, $f(1)=13$, $f(n+2)=5f(n)+f(n+1)$ | $f(2)=38$, $f(3)=103$, $f(5)=808$, $f(10)=137633$ |
| $a_0=12$, $a_{n+1}=a_n+7$, $b_0=a_{11}$, $b_{n+1}=2b_n$ | $b_n = 89\cdot2^n$ → `89*2^13`, `89*2^84`, `89*2^241` |
| $a_0=6$, $a_{n+1}=a_n+5$, $b_0=a_{13}$, $b_{n+1}=6b_n$ | $b_n = 71\cdot6^n$ → $b_1=426$, $b_3=15336$, `71*6^200` |
| $a_0=11$, $a_{n+1}=a_n+5$, $b_0=a_9$, $b_{n+1}=7b_n$ | $b_n = 56\cdot7^n$ |
| Kontraposisjon av $(p\Rightarrow\neg q)\Rightarrow(\neg s\Rightarrow t)$ | $(\neg s\land\neg t)\Rightarrow(p\land q)$ |
| Kontraposisjon av $(p\lor\neg q)\Rightarrow(s\lor\neg t)$ | $(\neg s\land t)\Rightarrow(\neg p\land q)$ |
| Strenger fra $S\to A\mid AB\mid BC\mid C$-grammatikken | bare `a` og `c` |
| Derivasjon `h : w ! w : t` | se [[00 Delprøve 1#14. Derivasjon steg for steg]] |
