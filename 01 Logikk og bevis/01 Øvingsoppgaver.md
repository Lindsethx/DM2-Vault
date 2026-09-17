---
tags: [øving, tema/01]
---
# 1 · Øvingsoppgaver – Logikk og bevis

[[01 Logikk og bevis|← Teori]] · [[01 Eksamensoppgaver|Eksamensoppgaver]] · [[01 Cheatsheet|Cheatsheet]]

> [!info] Slik bruker du sida
> Prøv selv først. Åpne **Hint** hvis du står fast. Åpne **Løsning** når du har et svar.

## Oppvarming

### 1.1 Element eller delmengde? (lett)
La $S = \{1, \{2\}, \{1,2\}, \emptyset\}$. Sant eller usant?
a) $\{2\}\in S$  b) $\{2\}\subseteq S$  c) $\{1\}\subseteq S$  d) $\emptyset\in S$  e) $\emptyset\subseteq S$  f) $\{\{2\}\}\subseteq S$
g) Hvor mange delmengder har $S$?

> [!tip]- Hint
> Skriv opp de fire elementene i $S$. For $\subseteq$: se på elementene **inni** mengden til venstre. Se [[Oppskrift – Element eller delmengde]].

> [!success]- Løsning
> Elementer: $1$, $\{2\}$, $\{1,2\}$, $\emptyset$.
> a) **T** – står på lista
> b) **F** – elementet inni er $2$, og $2\notin S$
> c) **T** – $1\in S$
> d) **T** – står på lista
> e) **T** – tom mengde er delmengde av alt
> f) **T** – elementet inni er $\{2\}$, som er i $S$
> g) $2^4 = 16$

### 1.2 Mengder av multipler (lett)
Skriv enklere: a) $\{4n\mid n\in\mathbb N\}\cap\{6n\mid n\in\mathbb N\}$  b) $\{8n\}\cup\{48n\}$  c) $\{3n\}\cap\{21n\}$

> [!tip]- Hint
> Snitt → [[LCM]]. Union → deler det ene tallet det andre?

> [!success]- Løsning
> a) $\{12n\}$  b) $\{8n\}$ (fordi $8\mid 48$)  c) $\{21n\}$
> > [!casio] `LCM(4,6)` → 12

### 1.3 Implikasjon (lett)
Hvilke er sanne? a) $1 = 2\Rightarrow 3 = 4$  b) $2 = 2\Rightarrow 3 = 4$  c) $1 = 2\Rightarrow 3 = 3$

> [!tip]- Hint
> $p\Rightarrow q$ er bare usann når $p$ = T og $q$ = F. Se [[Implication]].

> [!success]- Løsning
> a) **T** (usann premiss)  b) **F** (T ⇒ F)  c) **T**

### 1.4 Sannhetstabell (lett)
Vis med sannhetstabell at $p\Rightarrow q\equiv\neg p\lor q$.

> [!success]- Løsning
> | $p$ | $q$ | $\neg p$ | $\neg p\lor q$ | $p\Rightarrow q$ |
> |---|---|---|---|---|
> | F | F | T | T | T |
> | T | F | F | F | F |
> | F | T | T | T | T |
> | T | T | F | T | T |
>
> Kolonne 4 og 5 er like i alle rader ⇒ ekvivalente.

### 1.5 Kontraposisjon (middels)
Skriv kontraposisjonen til $(p\land q)\Rightarrow\neg r$ og forenkle.

> [!tip]- Hint
> Neger begge sider **og bytt plass**. Bruk [[De Morgan's laws|De Morgan]] på $\neg(p\land q)$.

> [!success]- Løsning
> $\neg\neg r\Rightarrow\neg(p\land q)$, altså $r\Rightarrow(\neg p\lor\neg q)$.

### 1.6 Kvantorer (middels)
Over $\mathbb{N}$: a) $\forall x\,\exists y\,(y > x)$  b) $\exists y\,\forall x\,(y > x)$  c) $\forall x\,\exists y\,(y < x)$

> [!success]- Løsning
> a) **Sann** – ta $y = x + 1$.
> b) **Usann** – da måtte $y > y$.
> c) **Usann** – for $x = 0$ finnes ingen $y < 0$ i $\mathbb N$.

### 1.7 Inferensbevis (middels)
Bevis med inferensregler: $(p\land q)\Rightarrow(q\lor r)$.

> [!tip]- Hint
> To steg: fjern noe, legg til noe. Se [[Inference rules]].

> [!success]- Løsning
> $$\begin{aligned}p\land q &\equiv q\land p && \text{komm. }\land\\ &\Rightarrow q && \text{conjunctive simplification}\\ &\Rightarrow q\lor r && \text{disjunctive amplification}\end{aligned}$$

### 1.8 Peano: regn ut $2 + 1$ (lett)

> [!tip]- Hint
> Skriv $2 = s(1)$ og bruk +.2 til venstre side er 0.

> [!success]- Løsning
> $2 + 1 = s(1) + 1 \overset{+.2}{=} s(1+1) = s(s(0)+1)\overset{+.2}{=} s(s(0+1))\overset{+.1}{=} s(s(1)) = 3$

### 1.9 Egendefinert presedens (quiz-stil)
«+» har **høyere** presedens enn «−», og «−» er **høyreassosiativ**. Regn ut $10 - 4 - 1 + 2$.

> [!success]- Løsning
> Først $+$: $1 + 2 = 3$ → $10 - 4 - 3$. Høyreassosiativ: $10 - (4 - 3) = 9$.

### 1.10 Divisjon med rest (quiz-stil)
Finn $q$ og $r$ med $0\le r< d$: a) $-17$ delt på $5$  b) $3201$ delt på $154$

> [!success]- Løsning
> a) $q = -4$, $r = 3$  b) $q = 20$, $r = 121$. Se [[Division algorithm]].

### 1.11 Finn feilen (eksamen-stil)
«Påstand: $x^2 = x\Rightarrow x = 1$. Bevis: del begge sider på $x$.» Hva er feil?

> [!success]- Løsning
> Kan ikke dele på $x$ når $x = 0$. Riktig: $x = 0\lor x = 1$. Bevis med tilfeller: $x = 0$ gir $0 = 0$ ✔; $x\ne 0$ → del på $x$ → $x = 1$.

## Fra øving 1 (kursets oppgaver)

### Ø1.1 Delmengder
$S = \{0, \{1\}, \{\{2\}\}, \{\{\{3\}\}\}\}$. Antall ekte delmengder? Sant/usant for $\{0,1,2,3\}\subseteq S$, $\{0,1,2,3\}\in S$, $\{0\}\subseteq S$, $\{0\}\in S$, $\{1\}\subseteq S$, $\{1\}\in S$.

> [!success]- Løsning
> Løst i detalj i [[Oppskrift – Element eller delmengde]]. Kort: 15; F, F, T, F, F, T.

### Ø1.2 Sannhetsverdier
a) $1 = 2\Rightarrow 3 = 4$  b) $\exists x\forall y\,F\Rightarrow\forall y\exists x\,F$  c) $\forall y\exists x\,F\Rightarrow\exists x\forall y\,F$

> [!success]- Løsning
> a) **Sann** (usann premiss).
> b) **Alltid sann**: finnes én $x_0$ som virker for alle $y$, kan du bruke $x_0$ for hver $y$.
> c) **Ikke alltid sann**: moteksempel $F = (x = y)$ over $\mathbb N$. For hver $y$ finnes $x$ ($x = y$), men ingen $x$ er lik alle $y$.

### Ø1.3 Logisk gåte
To menn, én i rød og én i blå skjorte, heter Andrew og Bob. Blå sier «Jeg er Andrew». Rød sier «Jeg er Bob». Minst én løy. Hvilken farge har Andrew?

> [!tip]- Hint
> Hvis blå snakker sant, hva vet du da om rød?

> [!success]- Løsning
> Utsagnene er enten **begge sanne** (blå = Andrew, rød = Bob) eller **begge usanne** (blå = Bob, rød = Andrew). Minst én løy → begge løy → blå er Bob → **Andrew har rød skjorte**.

### Ø1.4 Bevis $n^1 = n$ med Peano
> [!success]- Løsning
> $n^1 = n^{s(0)} \overset{\hat{}.2}{=} n^0\cdot n \overset{\hat{}.1}{=} s(0)\cdot n\overset{\cdot.2}{=} 0\cdot n + n\overset{\cdot.1}{=} 0 + n\overset{+.1}{=} n$

### Ø1.5 Regn ut $2^3$ med Peano
> [!tip]- Hint
> Pakk ut eksponenten: $2^3 = 2^2\cdot 2 = (2^1\cdot 2)\cdot 2 = \dots$ Regn så produktene innenfra. Du trenger $1\cdot 2$, $2\cdot 2$, $4\cdot 2$ og noen addisjoner.

> [!success]- Løsning (skissert)
> $2^3 \overset{\hat{}.2}{=} 2^2\cdot 2 \overset{\hat{}.2}{=} (2^1\cdot 2)\cdot 2\overset{\hat{}.2}{=}((2^0\cdot 2)\cdot 2)\cdot 2\overset{\hat{}.1}{=}((1\cdot 2)\cdot 2)\cdot 2$
> - $1\cdot 2 = s(0)\cdot 2 = 0\cdot 2 + 2 = 0 + 2 = 2$
> - $2\cdot 2 = s(1)\cdot 2 = 1\cdot 2 + 2 = 2 + 2$, og $2 + 2 = s(1) + 2 = s(1 + 2) = s(s(0) + 2) = s(s(0+2)) = s(s(2)) = 4$
> - $4\cdot 2 = 3\cdot 2 + 2 = \dots = 8$ (samme mønster)
>
> Svar: $2^3 = 8$.
