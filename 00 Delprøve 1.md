---
tags: [quiz, delprøve]
aliases: [Delprøve 1, Test 1, Quiz 1, Delprøve1]
---
# Delprøve 1 (Test 1) – oversikt

[[00 Hjem|← Hjem]] · [[00 Quiz-oversikt|Quiz-oversikt]] · [[00 Delprøve 1 – tidligere forsøk|Tidligere forsøk]]

> [!info] Fakta om prøven
> - **Tema 1–3:** [[01 Logikk og bevis|Concepts/logikk]], [[02 Induksjon og rekursjon|Induksjon/rekursjon]], [[03 Grammatikker|Grammatikker]]
> - **30 minutter**, lukkes automatisk når tida går ut
> - **3 oppgaver à 1 poeng** + oppgave 4 = **signeringskode** (0 poeng, men **prøven teller ikke uten den**)
> - Delpoeng på alle oppgaver (0,25 / 0,33 / 0,6 / 0,88 …) – svar på alt, også det du er usikker på
> - Ett forsøk per uke, beste teller

> [!warning] Signeringskoden
> Oppgave 4 gir deg en 4-sifret **key**. Du må gi den til eksamensvakten og skrive inn den 5-sifrede koden du får tilbake. **Uten kode = 0 på hele prøven.** Åpne oppgave 4 med en gang du starter, slik at du vet nøkkelen tidlig og ikke må stresse på slutten.

> [!tip] Tidsbruk (fra tidligere forsøk)
> 100 %-forsøkene tok 9, 17, 21 og 28 min. De svakeste forsøkene brukte 24–27 min – det er ikke tid som feller deg, det er feil metode. Regn med ~8 min per oppgave og sett av 3 min til kontroll.

## Oppgavetypene som har dukket opp

| Type                         | Hva du gjør                                  | Oppskrift                                            |
| ---------------------------- | -------------------------------------------- | ---------------------------------------------------- |
| Sannhetstabell               | fyll ut 8 rader, **forenkle formelen først** | [[Oppskrift – Sannhetstabell]]                       |
| Mengder: $\in$ / $\subseteq$ | kryss av alle sanne                          | [[Oppskrift – Element eller delmengde]]              |
| Multipler $\cup$ / $\cap$    | lcm / deler-sjekk                            | [[Union and intersection]]                           |
| Kontraposisjon               | velg venstre- og høyreside                   | [[Contrapositive]]                                   |
| Kvantor-utsagn               | kryss av alle sanne                          | [[Quantifiers]]                                      |
| Gyldige konklusjoner         | hva følger av premissene                     | [[Inference rules]]                                  |
| Rekursiv følge               | regn ledd, svar som **uttrykk**              | [[Recursive definition]]                             |
| gcd / lcm                    | Casio eller primfaktorisering                | [[Oppskrift – GCD, LCM og Bézout]]                   |
| Primtallsfaktorisering       | skriv `p^e * q^f`                            | [[Prime factorization]]                              |
| Tallbaser                    | base + **mellomregning i liste**             | [[Oppskrift – Tallbaser]]                            |
| Divisjon med rest            | kvotient + rest, også negative               | [[Oppskrift – Divisjon med rest]]                    |
| Egendefinert presedens       | bobler + assosiativitet                      | [[Oppskrift – Egendefinert presedens]]               |
| Hvilke strenger genereres    | sjekk om ikke-terminaler kan avsluttes       | [[Oppskrift – Hvilket språk genererer grammatikken]] |
| EBNF → 4-tuppel              | X1, X2, X3 for `{}`, `[]`                    | [[Oppskrift – EBNF til 4-tuppel]]                    |
| Derivasjon med `>>`          | ett steg om gangen                           | [[Oppskrift – Derivasjon og syntakstre]]             |
| Tvetydighet per startsymbol  | True/False for hver                          | [[Oppskrift – Sjekke tvetydighet]]                   |

---

## 1. Sannhetstabell
**Forenkle formelen før du fyller ut.** Deluttrykk som $q\Rightarrow q$ eller $p\land p$ er konstante.

> [!example] Fra forsøkene
> - $r\land(p\lor(q\Rightarrow q))$: $q\Rightarrow q$ er alltid T, så hele uttrykket $= r$ → svaret er rett og slett r-kolonnen.
> - $r\Rightarrow(q\lor(p\land p))$: $= r\Rightarrow(q\lor p)$. Bare **én** rad er False: $p$=F, $q$=F, $r$=T. (Her ble det 0,88 fordi den ene raden ble T.)

**Felle:** å svare «alt sant». Finn radene der en implikasjon har sann venstreside og usann høyreside.

## 2. Mengder: $\in$ eller $\subseteq$
> [!example] $S = \{2, \{2,3\}, \{3\}, \{\{2\}\}, \{\{3\}\}\}$ – sanne utsagn
> ✔ $2\in S$ · ✔ $\{3\}\in S$ · ✔ $\{2\}\subseteq S$ (elementet inni er 2, og $2\in S$) · ✔ $\{\{3\}\}\subseteq S$ (elementet inni er $\{3\}$, som er i $S$)
> ✘ $\{2\}\in S$ (det som står er $\{\{2\}\}$) · ✘ $3\in S$ · ✘ $3\subseteq S$ (tall er aldri delmengde) · ✘ $2\subseteq S$ · ✘ $\{\{2\}\}\subseteq S$ (krever $\{2\}\in S$) · ✘ $\{3\}\subseteq S$ (krever $3\in S$)

## 3. Multipler: union og snitt
$\{x n\}\cap\{y n\} = \{\operatorname{lcm}(x,y)\,n\}$ · $\{xn\}\cup\{yn\} = \{\min\text{-tallet}\}$ **bare hvis** det ene deler det andre.

> [!example] Fasit fra forsøk
> $\{5n\}\cup\{10n\} = \{5n\}$ · $\{24n\}\cup\{6n\} = \{6n\}$ · $\{2n\}\cap\{8n\} = \{8n\}$ · $\{18n\}\cap\{45n\} = \{90n\}$

## 4. Kontraposisjon
Kontraposisjonen av $A\Rightarrow B$ er $\neg B\Rightarrow\neg A$: **neger begge sider og bytt plass**.

> [!example] Fra forsøkene
> - $(p\Rightarrow\neg q)\Rightarrow(\neg s\Rightarrow t)$ → $(\neg s\land\neg t)\Rightarrow(p\land q)$
> - $(p\lor\neg q)\Rightarrow(s\lor\neg t)$ → $(\neg s\land t)\Rightarrow(\neg p\land q)$
>
> Regnestykket: $\neg(A\Rightarrow B) = A\land\neg B$, $\neg(A\lor B) = \neg A\land\neg B$.

## 5. Kvantor-utsagn («Mark all true statements»)
Formen er alltid $\forall x\exists y$ eller $\exists y\forall x$ av $(p(x)\land\text{betingelse})\Rightarrow(p(y)\land\text{relasjon})$.

**Slik løser du raskt:**
1. Finn hvilke $x$ som oppfyller **venstresiden**. Ingen? → implikasjonen er sann for alle $x$ → **utsagnet er sant**.
2. Ellers: sjekk om det finnes en $y$ som gjør høyresiden sann for de $x$-ene.
3. $\exists y\forall x$ krever **én og samme** $y$ for alle $x$ – knytter høyresiden $y$ til $x$ (som $x=y$, $x<y$), er den nesten alltid usann.

> [!example] $p(x)$ = «$x$ er en potens av 3»
> $\exists y\forall x\,(p(x)\land x\ge3)\Rightarrow(p(y)\land x=y)$ er **usann**: $x=3$ krever $y=3$, men da feiler $x=9$. (Dette var feilen i 83 %-forsøket.)

## 6. Gyldige konklusjoner fra premisser
En konklusjon er gyldig hvis den er sann i **alle** modeller som oppfyller premissene. Metode: skriv opp det du vet sikkert, og la resten være fritt.

> [!example] Premisser: $u\lor g$, $\neg g\Rightarrow\neg r$, $\neg v\Rightarrow\neg g$, $\neg r\land u$, $v$
> Sikkert: $u$ = T, $v$ = T, $r$ = F. $g$ er **fri** (både T og F gir gyldige modeller).
> Gyldige konklusjoner: $\neg r$ ✔, $r\Rightarrow v$ ✔ (usann venstreside), $\neg v\Rightarrow r$ ✔ (usann venstreside).
> Ikke gyldige: alt som sier noe om $g$ ($\neg g$, $r\lor g$, $v\land g$), og $\neg v\lor r$.
>
> **Felle:** å glemme implikasjonene som er sanne fordi venstresiden er usann. Der tapte 1,33-forsøket 2 av 3 poeng.

## 7. Rekursive følger
To varianter:
- **Direkte:** $f(0)=5$, $f(1)=13$, $f(n+2)=f(n)\cdot5+f(n+1)$ → $f(2)=38$, $f(3)=103$, $f(5)=808$, $f(10)=137633$. Bruk RECUR.
- **To følger:** $a_0=12$, $a_{n+1}=a_n+7$, $b_0=a_{11}$, $b_{n+1}=b_n\cdot2$. Først $a_{11} = 12 + 11\cdot7 = 89$, så $b_n = 89\cdot2^n$. Svar **som uttrykk**: `89*2^241`.

> [!tip] Svarformat
> Feltet godtar uttrykk (`56*7^205`). Du skal **ikke** regne ut gigantiske tall – og du rekker det ikke.

> [!casio] RECUR
> $a_{n+2}$-linja: F3 ($a_{n+1}$), F2 ($a_n$). Sett $a_0,a_1$ i SET/RANG, TABL for tabellen. Se [[00 Casio-guide#RECUR – rekursive følger]].

## 8. gcd, lcm og primtallsfaktorisering
> [!example] Fasit fra forsøk
> $\gcd(312,540)=12$, $\operatorname{lcm}=14040$ · $\gcd(552,324)=12$, $\operatorname{lcm}=14904$ · $\gcd(384,108)=12$, $\operatorname{lcm}=3456$ · $\gcd(408,576)=24$, $\operatorname{lcm}=9792$

Primtallsfaktorisering skrives `2^3 * 13^1`, `2^1*3^2*5^2`, `827^1` – **alle primtall med eksponent**, også eksponent 1, og bare distinkte primtall.

> [!casio] `GCD(312,540)` og `LCM(312,540)` gir svaret direkte. Er tallet primtall? Test primtall opp til $\sqrt n$.

## 9. Tallbaser med mellomregning
Du skal gi både tallet **og** lista med mellomregninger: dividenden og hver kvotient, ned til 0.

> [!example] Fasit fra 100 %-forsøket
> $2842_{10} = 42332_5$ med `[2842, 568, 113, 22, 4, 0]`
> $2842_{10} = 5J4_{22}$ med `[2842, 129, 5, 0]` (J = 19)
> $1011001101_2 = 717_{10} = 32C_{15}$ med `[717, 47, 3, 0]`

**Felle:** lista starter med selve tallet og slutter med 0. Sifre over 9 skrives A, B, C, … (A=10).

## 10. Divisjon med kvotient og rest
Resten skal alltid være $0\le r< d$ – rund kvotienten **ned**, også for negative tall.

> [!example] Fasit fra forsøk
> $2910/114 = 25$ rest $60$ · $-2397/156 = -16$ rest $99$ · $3006/141 = 21$ rest $45$ · $1730/102 = 16$ rest $98$

## 11. Egendefinert presedens
1. Høyeste presedens først: sett parentes rundt hver «boble».
2. Flere like operatorer i en boble: bruk assosiativiteten (høyre-til-venstre = innerst til høyre).
3. `/` er **heltallsdivisjon** – rund ned. `und` **bare** ved deling på 0.

> [!example] Tre reelle oppgaver med fasit
> **Regler:** `/`=4 R→L, `-`=3 R→L, `+`=2 R→L, `*`=1 L→R
> - $5+10-10-10$: $10-(10-10)=10$, så $5+10 = \mathbf{15}$
> - $3+2*13+3$: $+$ binder sterkere enn $*$ → $(3+2)*(13+3) = \mathbf{80}$
> - $3*2/2/2*13$: $2/(2/2) = 2$ → $3*2*13 = \mathbf{78}$
> - $10-5-3+2+13-3$: $10-(5-3)=8$, $13-3=10$ → $8+(2+10) = \mathbf{20}$
>
> **Regler:** `-`=4 R→L, `+`=3 L→R, `/`=2 L→R, `*`=1 L→R
> - $4+7-7-7 = 4+7 = \mathbf{11}$ (fordi $7-(7-7)=7$)
> - $13+8*10+12 = (13+8)*(10+12) = \mathbf{462}$
> - $13*8/8/8*10$: $(8/8)/8 = 0$ → $\mathbf{0}$ (ikke `und`!)
> - $7+4+13-8-10+12$: $13-(8-10)=15$ → $7+4+15+12 = \mathbf{38}$
>
> **Regler:** `/`=4 L→R, `+`=3 L→R, `*`=2 R→L, `-`=1 L→R
> - $14+1-1-1 = 15-1-1 = \mathbf{13}$
> - $1+9*9+13 = 10*22 = \mathbf{220}$
> - $1*9/9/9*9$: $(9/9)/9 = 0$ → $\mathbf{0}$
> - $1-14*1+9-9-13$: $(1+9)=10$, $14*10=140$ → $1-140-9-13 = \mathbf{-161}$

> [!warning] De to klassiske feilene
> 1. **$x/x/x$ er 0**, ikke 1 og ikke `und` (heltallsdivisjon, venstre-assosiativ). `und` får du bare hvis du faktisk deler på 0 – f.eks. ved høyre-assosiativ `/` der den indre divisjonen blir 0.
> 2. **Laveste presedens regnes sist:** står `*` nederst i tabellen, deles uttrykket rundt `*`, og alt annet regnes først.

## 12. Hvilke strenger kan grammatikken generere?
**Sjekk først om hver ikke-terminal kan bli til bare terminaler.** En ikke-terminal med bare regler som `B → Bb` blir aldri ferdig, og alle regler som bruker den er døde.

> [!example] Fasit fra forsøk
> $G = (\{a,b,c\},\{S,A,B,C\},S,\{(S,A),(S,AB),(S,BC),(S,C),(A,a),(A,aA),(B,Bb),(C,Cc),(C,c)\})$
> $B$ har bare $B\to Bb$ → $B$ kan aldri avsluttes → $S\to AB$ og $S\to BC$ er ubrukelige.
> Igjen: $S\to A$ gir $a^n$ ($n\ge1$), $S\to C$ gir $c^n$ ($n\ge1$).
> **Riktige svar: `a` og `c`.** Alt annet (ab, bc, acc, abcccc, abbbcc, aaab, bb, abba) er umulig.

## 13. EBNF → 4-tuppel
Lag **én ny ikke-terminal per `{}`, `{}+` og `[]`** – også når to `[]` står etter hverandre.

| EBNF | Nye regler |
|---|---|
| `{ Y }` | `["X", []]`, `["X", ["X","Y"]]` |
| `{ Y }+` | `["X", ["Y"]]`, `["X", ["X","Y"]]` |
| `[ Y ]` | `["X", []]`, `["X", ["Y"]]` |
| `[ Y \| Z ]` | `["X", []]`, `["X", ["Y"]]`, `["X", ["Z"]]` |

> [!example] `Hog → cup { Cod } [ gym | Ape ]`
> `["Hog", ["cup","X2","X3"]]`, `["X2", []]`, `["X2", ["X2","Cod"]]`, `["X3", []]`, `["X3", ["gym"]]`, `["X3", ["Ape"]]`

**Formatfeller (dette kostet poeng i to forsøk):**
- Alle symboler i **anførselstegn**, også i reglene: `["Cod", ["inn","Ape"]]` – ikke `["Cod", ["inn", Ape]]`.
- Høyresiden er alltid en **liste**: `["X3", ["gym"]]`, ikke `["X3", "gym"]`.
- $\varepsilon$ = tom liste `[]`, og skal ikke inn i terminal- eller ikke-terminal-mengden.
- Husk de nye X-ene i `Nonterminals`.
- Terminaler er de små ordene (`pen`, `bed`, …), ikke-terminaler de med stor forbokstav.

## 14. Derivasjon steg for steg
Ett steg om gangen, én ikke-terminal erstattes per steg, adskilt med `>>`.

> [!example] Fasit fra 100 %-forsøket
> `E → F | E!E | ε`, `F → K | K:F | ε`, `K → t|l|j|w|h|g|ε`, streng `h : w ! w : t`
> `E >> E!E >> F!E >> F!F >> K:F!F >> K:F!K:F >> K:K!K:F >> K:K!K:K >> h:K!K:K >> h:w!K:K >> h:w!w:K >> h:w!w:t`

**Metode:** finn toppstrukturen (her `!`), del strengen i to, og jobb deg nedover mot terminalene. Skriv hele strengen på nytt i hvert steg.

## 15. Tvetydighet per startsymbol
Du får en grammatikk og skal svare True/False for hvert startsymbol.

> [!example] Fasit fra forsøk (0,6/1 – to feil)
> `M→N|NxN`, `N→F|NcN|ε`, `F→E|vFv|ε`, `V→E|qE[q]|ε`, `E→h|hE[h]|ε`
> **Alle fem er tvetydige (True).**
> Nøkkelen er $E$: strengen `h` har to trær – `E→h`, og `E→hE[h]` med $E\to\varepsilon$ og valgfri `h` brukt. Når $E$ er tvetydig, arver $F$, $V$, $N$ og $M$ tvetydigheten.

> [!tip] Sjekk nederste nivå først
> Start med ikke-terminalen som ikke bruker andre. Er den tvetydig, er alle som kan nå den også tvetydige. Faresignaler: `ε` sammen med valgfrie deler `[ ]`, og regler som `A → A x A`.

---

## Sjekkliste før du starter
- [ ] Åpne oppgave 4, noter **key** og få signeringskoden tidlig
- [ ] Casio klar: GCD/LCM, Int÷/Rmdr, RECUR ([[00 Casio-guide]])
- [ ] Les presedens-tabellen **nedenfra og opp** (høyest tall = regnes først)
- [ ] Forenkle sannhetstabell-formelen før du fyller ut
- [ ] Svar på **alt** – det er delpoeng
- [ ] Rekursive følger: svar som uttrykk (`89*2^241`)
- [ ] EBNF: alt i anførselstegn, høyresider som lister, X-ene i Nonterminals
- [ ] Signeringskoden inn før du leverer

## Se også
- [[00 Delprøve 1 – tidligere forsøk]] – hva som ble riktig og galt i hvert forsøk
- [[00 Quiz-oversikt]] · [[00 Casio-guide]] · [[00 Cheatsheet – alt]]
