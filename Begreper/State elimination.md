---
aliases: [tilstandseliminering, NFA til regex, DFA til regex, state removal, fjerne tilstander]
tags: [begrep, tema/04]
---
# State elimination (NFA → regex)

> [!abstract] Kort sagt
> Fjern tilstander én og én, og erstatt veiene gjennom dem med **regex-merkede piler**. Når bare start og slutt er igjen, står svaret på pila.

## Algoritmen
1. **Normaliser:** ny start $ini \xrightarrow{\varepsilon}$ gammel start. Alle gamle slutt-tilstander $\xrightarrow{\varepsilon} acc$.
2. Velg en tilstand $X$ å fjerne. For **hvert par** (inn-nabo $p$, ut-nabo $q$):
   $$R_{pq}^{\text{ny}} = R_{pq} \;\Big|\; R_{pX}\,(R_{XX})^*\,R_{Xq}$$
   ($R_{XX}$ er løkka på $X$; mangler den, dropp stjerneleddet.)
3. Fjern $X$. Gjenta.
4. Til slutt: $ini \xrightarrow{r} acc$. Svaret er $r$.

> [!example] $A$ (start) $\xrightarrow{a} B$ (slutt), $B \xrightarrow{a} B$, $B\xrightarrow{b} A$
> - Normaliser: $ini \xrightarrow{\varepsilon} A$, $B \xrightarrow{\varepsilon} acc$.
> - Fjern $A$ (inn: $ini$, $B$; ut: $B$):
>   - $ini \to B$: $\varepsilon a = a$
>   - $B \to B$: $a \mid ba$
> - Fjern $B$ (inn: $ini$; ut: $acc$; løkke $a|ba$): $ini \to acc$: $a(a|ba)^*$
> - **Svar:** $a(a\mid ba)^*$

> [!tip] Rekkefølge
> Fjern først tilstander med få inn/ut-piler. Og **forenkle underveis** ($\varepsilon r = r$, $a^+b \mid b = a^*b$) – løsningsforslagene gjør det, men sier at det er lov å la være.

## Se også
[[Oppskrift – NFA til regex]] · [[Regular expression]]
