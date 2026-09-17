---
tags: [eksamen, tema/03]
---
# 3 · Eksamensoppgaver – Grammatikker

[[03 Grammatikker|← Teori]] · [[03 Øvingsoppgaver|Øvingsoppgaver]] · [[03 Cheatsheet|Cheatsheet]]

## 2025 – Oppgave 3: derivasjon, trær og tvetydighet
$G = (\{a,b,c\}, \{A,B,C\}, A, \{A\to a, A\to Aa, A\to B, A\to BB, B\to b, B\to Bb, B\to C, B\to CC, C\to c, C\to CC\})$
(a) Derivasjon for «cc». (b) Alle syntakstrær for «cc» – tvetydig? (c) Endres det med annet startsymbol?

**Metode:** [[Oppskrift – Sjekke tvetydighet]]

> [!tip]- Hint
> Fra $A$ kan du nå «cc» via $B\to C\to CC$, via $B\to CC$, eller via $A\to BB$.

> [!success]- Løsning
> (a) $A\to B\to C\to CC\to cC\to cc$
> (b) Tre trær:
> 1. $A\to B\to C\to CC\to cc$
> 2. $A\to B\to CC\to cc$
> 3. $A\to BB$, hver $B\to C\to c$
>
> Mer enn ett → **tvetydig**.
> (c) Start $B$: tre 1 og 2 finnes fortsatt → tvetydig. Start $C$: bare ett tre for «cc», men «ccc» har to ($C\to CC$ der enten venstre eller høyre $C\to CC$) → tvetydig. Alle startsymboler gir tvetydig grammatikk.

## 2024 – Oppgave 3: tvetydighet fra derivasjoner
Tre derivasjoner:
1. $E\to L{=}R\to L{=}3\to L{+}L{=}3\to 1{+}L{=}3\to 1{+}2{=}3$
2. $E\to L{=}R\to 1{=}R\to 1{=}R{+}R\to 1{=}2{+}R\to 1{=}2{+}3$
3. $E\to L{=}R\to L{+}L{=}R\to 1{+}L{=}R\to 1{+}2{=}R\to 1{+}2{=}3$

Diskuter tvetydigheten til grammatikken.

> [!tip]- Hint
> Tegn trærne. Er 1 og 3 samme tre? Er 2 samme streng som de andre? Hvilke regler *må* finnes?

> [!success]- Løsning
> Tre 1 og 3 er **like** (bare ulik rekkefølge) → ikke tvetydighet. Tre 2 er for en **annen streng** → ikke tvetydighet.
> Men derivasjonene viser at reglene $L\to L+L$ og $R\to R+R$ finnes. Hver av dem gir to trær for f.eks. `1+2+3` → grammatikken **må** være tvetydig.

## 2023 – Oppgave 3: fra tre til derivasjon og grammatikk
Syntakstre for `1*(2+3*4)` med nodene X, T, F (se PDF for figur).

**Metode:** [[Oppskrift – Derivasjon og syntakstre]] (del C og D)

> [!success]- Løsning
> (a) $X\to T\to T*F\to F*F\to 1*F\to 1*(X)\to 1*(X+T)\to 1*(T+T)\to 1*(F+T)\to 1*(2+T)\to 1*(2+T*F)\to 1*(2+F*F)\to 1*(2+3*F)\to 1*(2+3*4)$
> (b) $G = (\{\text{number}, *, +, (, )\}, \{X,T,F\}, X, \{(X, X+T), (X,T), (T, T*F), (T,F), (F,\text{number}), (F, (X))\})$

## 2022 – Oppgave 3: if-then-else
`s → 'true' | 'false' | 'if' s 'then' s [ 'else' s ]`
(a) Derivasjon av `if true then if false then true else false`. (b) Tvetydig?

> [!success]- Løsning
> (a) $s\to\text{if } s\text{ then } s\to\text{if true then } s\to\text{if true then if } s\text{ then } s\text{ else } s\to\dots\to\text{if true then if false then true else false}$
> (b) **Tvetydig** – dangling else: `else false` kan høre til det indre `if` (tre 1) eller det ytre `if` (tre 2).

## 2021 – Oppgave 3: EBNF → 4-tuppel
```
real    → 'digit' { 'digit' } '.' { 'digit' } [ scaling ]
scaling → 'E' [ '+' | '-' ] 'digit' { 'digit' }
```

**Metode:** [[Oppskrift – EBNF til 4-tuppel]]

> [!success]- Løsning
> Nye ikke-terminaler: digit_rep, scaling_opt, sign_opt.
> $G = (\{\text{digit}, ., E, +, -\},\ \{\text{real}, \text{scaling}, \text{digit\_rep}, \text{scaling\_opt}, \text{sign\_opt}\},\ \text{real},\ R)$
> $R$ = { (real, digit digit_rep . digit_rep scaling_opt), (digit_rep, ), (digit_rep, digit_rep digit), (scaling_opt, ), (scaling_opt, scaling), (scaling, E sign_opt digit digit_rep), (sign_opt, ), (sign_opt, +), (sign_opt, -) }
>
> (Løsningsforslaget glemmer `'digit' digit_rep` på slutten av scaling-regelen – ta det med.)

## 2021 – Oppgave 4: derivasjon fra syntakstre
Tre for `(ok)?a:b+c+d` med nodene X, C, O (se PDF).

> [!success]- Løsning
> $X\to XOX\to XOd\to C?X{:}XOd\to C?X{:}XOXOd\to C?X{:}XOcOd\to(X)?X{:}XOcOd\to(ok)?X{:}XOcOd\to(ok)?a{:}XOcOd\to(ok)?a{:}bOcOd\to(ok)?a{:}b+cOd\to(ok)?a{:}b+c+d$
