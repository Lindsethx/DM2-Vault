---
tags: [øving, tema/06]
---
# 6 · Øvingsoppgaver – Relasjoner

[[06 Relasjoner|← Teori]] · [[06 Eksamensoppgaver|Eksamensoppgaver]] · [[06 Cheatsheet|Cheatsheet]]

## Oppvarming

### 6.1 Liten relasjon (lett)
$R = \{(1,1),(2,2),(3,3),(1,2),(2,1)\}$ på $\{1,2,3\}$. Egenskaper? Ekvivalens? Klasser?

> [!success]- Løsning
> Refleksiv ✔, symmetrisk ✔, antisymmetrisk ✘ ($(1,2),(2,1)$), transitiv ✔.
> Ekvivalensrelasjon. Klasser: $\{1,2\}$, $\{3\}$.

### 6.2 Mod 3 (lett)
$aRb\iff 3\mid(a-b)$ på $\mathbb Z$. Bevis at $R$ er en ekvivalensrelasjon og list klassene.

> [!tip]- Hint
> Transitiv: $a - c = (a - b) + (b - c)$.

> [!success]- Løsning
> - Refleksiv: $a - a = 0 = 3\cdot 0$
> - Symmetrisk: $a - b = 3n\Rightarrow b - a = 3(-n)$
> - Transitiv: $a - b = 3n$, $b - c = 3m\Rightarrow a - c = 3(n+m)$
>
> Klasser: $[0] = \{\dots,-3,0,3,\dots\}$, $[1] = \{\dots,-2,1,4,\dots\}$, $[2] = \{\dots,-1,2,5,\dots\}$.

### 6.3 Transitiv? (middels)
$M = \begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$. Er relasjonen transitiv? Antisymmetrisk?

> [!success]- Løsning
> $M\odot M$ har 1 på (1,3), men $M$ har 0 → **ikke transitiv**. Ingen $m_{ij} = m_{ji} = 1$ med $i\ne j$ → **antisymmetrisk**.

### 6.4 Moteksempler (lett)
Gi et moteksempel: a) $<$ er ikke refleksiv b) $\le$ er ikke symmetrisk c) «har samme paritet» er ikke antisymmetrisk d) $\{(1,2),(2,3)\}$ er ikke transitiv

> [!success]- Løsning
> a) $1 < 1$ usann  b) $1\le 2$ men ikke $2\le 1$  c) $1R3$, $3R1$, $1\ne 3$  d) mangler $(1,3)$

### 6.5 Minimalt vs minste (middels)
I $\{2, 3, 4, 6, 12\}$ ordnet med $\mid$: finn minimale, minste, maksimale og største elementer.

> [!success]- Løsning
> Minimale: $2, 3$. Minste: finnes ikke. Maksimale: $12$. Største: $12$ (alle deler 12).

### 6.6 Er det en partiell ordning? (middels)
$A\preceq B\iff A\subseteq B$ på $\mathcal P(\{1,2\})$. Partiell? Total?

> [!success]- Løsning
> Partiell ✔ (refleksiv, antisymmetrisk, transitiv). Ikke total: $\{1\}$ og $\{2\}$ er usammenlignbare.

## Fra øving 6 (kursets oppgaver)

### Ø6.1 Egenskaper og matrise
$R = \{(a,b),(b,c),(c,d),(d,e),(a,a),(b,b),(c,c),(e,c),(d,b),(c,a),(d,d),(e,e)\}$ på $\{a,b,c,d,e\}$.

> [!success]- Løsning
> - Refleksiv ✔ – alle fem $(x,x)$ er med
> - Symmetrisk ✘ – $(a,b)$ men ikke $(b,a)$
> - Antisymmetrisk ✔ – ingen par går begge veier
> - Transitiv ✘ – $(a,b),(b,c)$ men ikke $(a,c)$
>
> $$M_R = \begin{pmatrix}1&1&0&0&0\\0&1&1&0&0\\1&0&1&1&0\\0&1&0&1&1\\0&0&1&0&1\end{pmatrix}$$

### Ø6.2 Transpose som relasjon
> [!success]- Løsning
> Symmetrisk ✔. Ikke refleksiv, antisymmetrisk eller transitiv. Begrunnelse i [[Transpose]].

### Ø6.3 Union av relasjoner
Hva skjer med egenskapene for $R_1\cup R_2$?

> [!success]- Løsning
> - Refleksiv: **bevares** (begge har alle $(a,a)$)
> - Symmetrisk: **bevares** (snudd par finnes i samme $R_i$)
> - Transitiv: **bevares ikke** – $\{(1,2)\}\cup\{(2,3)\}$ mangler $(1,3)$
> - Antisymmetrisk: **bevares ikke** – $\{(1,2)\}\cup\{(2,1)\}$

### Ø6.4 NAND som matrise
> [!success]- Løsning
> $\begin{pmatrix}1&1\\1&0\end{pmatrix}$ (rader/kolonner F, T). Ingen identitet: $\text{nand}(F, x) = T\ne F$. Se [[Relation matrix]].

### Ø6.5 Leksikografisk ordning
> [!success]- Løsning
> Partiell ✔, total ✔ når tegnene er totalt ordnet. Se [[Lexicographic order]].

### Ø6.6 Partisjon → matrise
$P = \{\{a,d\},\{c,b,f\},\{e\}\}$
> [!success]- Løsning
> Se [[Partition]].

### Ø6.7 Partisjoner −20..20 med $=_{\%8}$
> [!success]- Løsning
> | Rest | Klasse |
> |---|---|
> | 0 | −16, −8, 0, 8, 16 |
> | 1 | −15, −7, 1, 9, 17 |
> | 2 | −14, −6, 2, 10, 18 |
> | 3 | −13, −5, 3, 11, 19 |
> | 4 | −20, −12, −4, 4, 12, 20 |
> | 5 | −19, −11, −3, 5, 13 |
> | 6 | −18, −10, −2, 6, 14 |
> | 7 | −17, −9, −1, 7, 15 |

### Ø6.8 Identitetsmatrisen er identitet for matriseprodukt
> [!success]- Løsning
> $(I_nA)_{ij} = \sum_k\delta_{ik}a_{kj} = a_{ij}$ fordi bare $k = i$ bidrar. Tilsvarende $(AI_n)_{ij} = a_{ij}$.

### Ø6.9 I en total ordning er hvert minimum et minste element
> [!success]- Løsning
> Se beviset i [[Least element]].
