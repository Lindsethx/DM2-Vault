---
tags: [øving, tema/04]
---
# 4 · Øvingsoppgaver – Automater og regex

[[04 Automater og regex|← Teori]] · [[04 Eksamensoppgaver|Eksamensoppgaver]] · [[04 Cheatsheet|Cheatsheet]]

## Oppvarming

### 4.1 Les regex (lett)
Beskriv språket: a) $(a|b)^*abb$  b) $(ab)^*$  c) $a^*b^*$  d) $(a|b)^*a(a|b)^*$

> [!success]- Løsning
> a) strenger over $\{a,b\}$ som slutter på abb
> b) $\varepsilon$, ab, abab, … (gjentatt «ab»)
> c) null eller flere a etterfulgt av null eller flere b
> d) strenger som inneholder minst én a

### 4.2 Skriv regex (lett)
a) Binærstrenger som starter med 1 og slutter med 0. b) Strenger over $\{a,b\}$ som inneholder «aa». c) Strenger over $\{a,b\}$ med nøyaktig én b.

> [!success]- Løsning
> a) $1(0|1)^*0$  b) $(a|b)^*aa(a|b)^*$  c) $a^*ba^*$

### 4.3 NFA → DFA (middels)
NFA over $\{a,b\}$: $q_0$ start, $q_0\xrightarrow{a,b}q_0$, $q_0\xrightarrow{a}q_1$, $q_1\xrightarrow{b}q_2$, $q_2$ slutt. Lag DFA.

> [!tip]- Hint
> Ingen ε-piler her, så closure er bare mengden selv. Start med $\{q_0\}$.

> [!success]- Løsning
> | DFA | mengde | a | b | slutt |
> |---|---|---|---|---|
> | A | $\{q_0\}$ | B | A | |
> | B | $\{q_0,q_1\}$ | B | C | |
> | C | $\{q_0,q_2\}$ | B | A | ✔ |
>
> Språk: strenger som slutter på «ab».

### 4.4 Minimer DFA (middels)
$A$ start. $A\xrightarrow{a}B$, $A\xrightarrow{b}C$, $B\xrightarrow{a}B$, $B\xrightarrow{b}D$, $C\xrightarrow{a}B$, $C\xrightarrow{b}C$, $D\xrightarrow{a}B$, $D\xrightarrow{b}C$. Slutt: $D$.

> [!success]- Løsning
> $P_0 = \{D\}, \{A,B,C\}$. På $b$: $B\to D$ (slutt), $A,C\to C$ → $P_1 = \{D\},\{B\},\{A,C\}$. $A$ og $C$ går til samme grupper → stabilt. Minimal DFA: $\{A,C\}$, $B$, $D$. Se [[DFA minimization]].

### 4.5 NFA → regex (middels)
$A$ start, $B$ slutt. $A\xrightarrow{a}B$, $B\xrightarrow{a}B$, $B\xrightarrow{b}A$.

> [!tip]- Hint
> Normaliser. Fjern $A$ først (den har inn fra $ini$ og $B$, ut til $B$).

> [!success]- Løsning
> Fjern $A$: $ini\to B$: $a$; $B\to B$: $a|ba$. Fjern $B$: $a(a|ba)^*$.

### 4.6 Grammatikk → NFA (lett)
`S → a S | b T`, `T → b T | ε`

> [!success]- Løsning
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> S
>   S --> S: a
>   S --> T: b
>   T --> T: b
>   T --> [*]
> ```
> Språk: $a^*b^+$.

### 4.7 Regex → høyreregulær grammatikk (middels)
$ab^*|c$

> [!success]- Løsning
> `S → a B | c F`, `B → b B | ε`, `F → ε`
> (eller `S → a B | c`, som også er lovlig: $A\to t$)

## Fra øving 4 (kursets oppgaver)

### Ø4.1 Regex for leksikalske enheter
a) flyttall som «0.0», «.0», «0.», «3.14159», «1.0E1», «1E-1», «1.0e10» b) tegn-literaler `'a'`, `'7'`, `'$'` c) nøkkelordene `class` og `for` uten skille på store/små bokstaver

> [!success]- Løsning
> a) $D = [0\text{-}9]$, $E = [eE][+-]?D^+$: $(D^+.D^*\mid D^*.D^+)E?\mid D^+E$
> b) `'[^'\\]'` – ett tegn mellom apostrofer (ikke `'` eller `\`). Med escape-sekvenser: `'([^'\\]|\\.)'`
> c) $[cC][lL][aA][sS][sS]\mid[fF][oO][rR]$

### Ø4.2 (*) Hvorfor er «-1» ikke et tall-literal i Java?
> [!success]- Løsning
> Minus er en **operator**. Lexeren gir tokenene `-` og `1`. Hvis `-1` var ett token, ville `x-1` lexes som `x` `-1` – to operander uten operator. Å holde fortegn utenfor literalen gjør grammatikken entydig.

### Ø4.3 Regex fra positive/negative eksempler
Positive: a, Au, B, hC, UiA, NaNa, aNaN, GoOgLe, WoRd, wOrD. Negative: AA, bb, Hallo, alOha, Acc, ddd, Word, WORD, word.

> [!tip]- Hint
> Se på store/små bokstaver. Hva har alle positive felles?

> [!success]- Løsning
> Mønster: **alternerende** store og små bokstaver.
> $[a\text{-}z]([A\text{-}Z][a\text{-}z])^*[A\text{-}Z]?\ \mid\ [A\text{-}Z]([a\text{-}z][A\text{-}Z])^*[a\text{-}z]?$
> (Testet mot alle 19 eksemplene.)

### Ø4.4 Regex → én NFA, så DFA
kw: `42|422`, sp: `4*2`, nu: `[1234]+`. Først passende kategori vinner.

> [!success]- Løsning
> NFA: se [[Oppskrift – Regex til NFA]]. DFA med 7 tilstander: se [[Oppskrift – NFA til DFA]] (tabellen «kw/sp/nu»). DFA-en er allerede minimal (alle tilstander skilles av token-type eller neste overgang).

### Ø4.5 Grammatikk → NFA
`S → A`, `A → aA | B`, `B → bC`, `C → ε | cC`

> [!success]- Løsning
> Se [[Oppskrift – Grammatikk og NFA]]. Språk $a^*bc^*$.

### Ø4.6 Minimer / regex / grammatikk for DFA-en A–F
> [!info] Figuren er ikke med i tekstutdraget
> Bruk figuren i øving 4 og følg [[Oppskrift – Minimere DFA]], [[Oppskrift – NFA til regex]] og [[Oppskrift – Grammatikk og NFA]]. Legg gjerne inn automaten som mermaid her når du har løst den.
