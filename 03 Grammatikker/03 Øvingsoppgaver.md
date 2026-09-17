---
tags: [øving, tema/03]
---
# 3 · Øvingsoppgaver – Grammatikker

[[03 Grammatikker|← Teori]] · [[03 Eksamensoppgaver|Eksamensoppgaver]] · [[03 Cheatsheet|Cheatsheet]]

## Oppvarming

### 3.1 Grammatikk som 4-tuppel (lett)
Skriv som 4-tuppel og beskriv språket: `S → 'a' S 'b' | ε`

> [!success]- Løsning
> $G = (\{a,b\}, \{S\}, S, \{(S, aSb), (S, )\})$. Språk: $a^nb^n$, $n\ge 0$.

### 3.2 EBNF → 4-tuppel (middels)
```
List → '[' [ Item { ',' Item } ] ']'
Item → 'x' | List
```

> [!tip]- Hint
> To EBNF-operatorer: `[ … ]` og `{ … }`. Lag én ny ikke-terminal for hver.

> [!success]- Løsning
> $X_1$ for `[ Item { ',' Item } ]`, $X_2$ for `{ ',' Item }`.
> - $T = \{[,\ ],\ ',',\ x\}$
> - $NT = \{\text{List}, \text{Item}, X_1, X_2\}$, $s = \text{List}$
> - $R$ = { (List, '[' X1 ']'), (X1, ), (X1, Item X2), (X2, ), (X2, X2 ',' Item), (Item, 'x'), (Item, List) }

### 3.3 Hvilket språk? (lett)
`S → A B`, `A → 'a' A | ε`, `B → 'b' B | 'b'`

> [!success]- Løsning
> $a^nb^m$ med $n\ge 0$, $m\ge 1$.

### 3.4 Er strengen i språket? (quiz-stil)
`S → 'a' S 'b' | 'a' 'b'`. Hvilke kan genereres? `aabb`, `abab`, `ab`, `ε`, `aaabbb`

> [!success]- Løsning
> `aabb` ✔, `abab` ✘, `ab` ✔, `ε` ✘ (ingen tom regel), `aaabbb` ✔

### 3.5 Derivasjon (middels)
Grammatikk: `E → 'num' | E O E | '(' E ')'`, `O → '+' | '*'`. Finn en derivasjon av `(1+2)*3`.

> [!tip]- Hint
> Toppstrukturen er `( … ) * 3`. Start med `E → E O E`.

> [!success]- Løsning
> $E\Rightarrow E\,O\,E\Rightarrow(E)\,O\,E\Rightarrow(E\,O\,E)\,O\,E\Rightarrow(1\,O\,E)\,O\,E\Rightarrow(1+E)\,O\,E\Rightarrow(1+2)\,O\,E\Rightarrow(1+2)*E\Rightarrow(1+2)*3$

### 3.6 Tvetydig? (middels)
`S → S S | 'a'`. Er grammatikken tvetydig?

> [!tip]- Hint
> Prøv `aaa`. Hvilken `S` splittes først?

> [!success]- Løsning
> Ja. `aaa` har to trær: $S\to SS$ med venstre $S\to SS$ (gruppering $(aa)a$) eller med høyre $S\to SS$ (gruppering $a(aa)$).
> ```mermaid
> graph TD
>   subgraph "Tre 1: (aa)a"
>   direction TB
>   A[S] --> B[S]
>   A --> C[S]
>   B --> D[S]
>   B --> E[S]
>   D --> d1[a]
>   E --> e1[a]
>   C --> c1[a]
>   end
>   subgraph "Tre 2: a(aa)"
>   direction TB
>   F[S] --> G[S]
>   F --> H[S]
>   G --> g1[a]
>   H --> I[S]
>   H --> J[S]
>   I --> i1[a]
>   J --> j1[a]
>   end
> ```

### 3.7 Tomt språk? (quiz-stil)
`S → A B`, `A → A 'a'`, `B → 'b'`. Hvilket språk?

> [!success]- Løsning
> $A$ har bare regelen $A\to Aa$ – blir aldri ferdig. Språket er **tomt** ($\emptyset$).

## Fra øving 3 (kursets oppgaver)

### Ø3.1 Hvilket språk? (1)
`s → A B C`, `A → a A | ε`, `B → b B | b`, `C → b C c | ε`

> [!success]- Løsning
> $a^n\,b^m\,b^kc^k$ med $m\ge 1$ → $\{a^nb^jc^k : j\ge k+1\}$. Se [[Language]].

### Ø3.2 Hvilket språk? (2)
`s → A B C`, `A → a A b | ε`, `B → b B c | ε`, `C → c C d | ε`

> [!success]- Løsning
> $a^nb^{n+m}c^{m+k}d^k$, $n,m,k\ge 0$.

### Ø3.3 (*) Hvilket språk? (3)
`s → A B C`, `A → A B | C`, `B → b B | ε`, `C → B C | A`

> [!success]- Løsning
> $A$ og $C$ kan aldri bli bare terminaler (alle regler inneholder $A$ eller $C$) → $L = \emptyset$.

### Ø3.4 Grammatikk for $a^nb^m$ – også type 3?
> [!success]- Løsning
> EBNF: `S → { 'a' } { 'b' }`. Type 3: `S → 'a' S | B`, `B → 'b' B | ε`.

### Ø3.5 Grammatikk for $a^nb^mc^n$ – type 2?
> [!success]- Løsning
> `S → 'a' S 'c' | B`, `B → 'b' B | ε`. Ja, kontekstfri.

### Ø3.6 (*) Grammatikk for $a^nb^nc^n$ – type 2?
> [!success]- Løsning
> Ikke mulig kontekstfritt – du må matche tre blokker. Trenger type 1 (kontekstsensitiv), f.eks.
> `S → a S B C | a B C`, `C B → B C`, `a B → a b`, `b B → b b`, `b C → b c`, `c C → c c`.

### Ø3.7 Derivasjon for `+-(a)+-(b)*-(-c)`
Grammatikk: `E → id | num | E O E | ( E ) | S E`, `O → * | + | - | /`, `S → + | -`

> [!tip]- Hint
> Del på det ytterste binære `+` (mellom `(a)` og `-(b)`). Venstre del: `+-(a)` = $S\,E$ med $E = S\,E$ osv.

> [!success]- Løsning (én mulighet)
> $E\Rightarrow E\,O\,E\Rightarrow S\,E\,O\,E\Rightarrow +E\,O\,E\Rightarrow +S\,E\,O\,E\Rightarrow +-E\,O\,E\Rightarrow +-(E)\,O\,E\Rightarrow +-(a)\,O\,E$
> $\Rightarrow +-(a)+E\Rightarrow +-(a)+E\,O\,E\Rightarrow +-(a)+S\,E\,O\,E\Rightarrow +-(a)+-E\,O\,E\Rightarrow +-(a)+-(E)\,O\,E$
> $\Rightarrow +-(a)+-(b)\,O\,E\Rightarrow +-(a)+-(b)*E\Rightarrow +-(a)+-(b)*S\,E\Rightarrow +-(a)+-(b)*-E$
> $\Rightarrow +-(a)+-(b)*-(E)\Rightarrow +-(a)+-(b)*-(S\,E)\Rightarrow +-(a)+-(b)*-(-E)\Rightarrow +-(a)+-(b)*-(-c)$
> Grammatikken er tvetydig, så andre oppdelinger er også riktige.

### Ø3.8 Er Java-statement-grammatikken tvetydig?
`Statement → … | 'if' ParExpression Statement ['else' Statement] | …`

> [!success]- Løsning
> **Ja** – dangling else. `if (a) if (b) x; else y;` har to trær: `else` kan høre til det indre eller det ytre `if`. (Java løser det med en regel utenfor grammatikken: `else` binder til nærmeste `if`.)
