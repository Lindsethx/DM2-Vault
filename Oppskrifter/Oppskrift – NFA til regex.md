---
tags: [oppskrift, tema/04]
---
# Oppskrift – NFA/DFA → regex (state elimination)

**Brukes på:** eksamen 2021, 2022, 2025 oppg. 4. Se [[State elimination]].

## Steg
1. **Normaliser:** legg til $ini\xrightarrow{\varepsilon}$start og alle slutt $\xrightarrow{\varepsilon}acc$.
2. **Slå sammen parallelle piler:** $p\xrightarrow{a}q$ og $p\xrightarrow{b}q$ → $p\xrightarrow{a|b}q$.
3. **Velg tilstand $X$ å fjerne.** Skriv opp:
   - inn-naboer $p_1, p_2, \dots$ (piler inn til $X$, ikke løkka)
   - ut-naboer $q_1, q_2, \dots$
   - løkka $L$ på $X$ (evt. ingen)
4. **For hvert par $(p, q)$:** ny pil $p\to q$ med
   $$R_{pq}\ \big|\ R_{pX}\,L^*\,R_{Xq}$$
   (Uten løkke: $R_{pX}R_{Xq}$.) Husk at $p = q$ gir en løkke på $p$.
5. **Fjern $X$.** Tegn den nye grafen (løsningsforslagene tegner etter hvert steg).
6. **Gjenta** til bare $ini\to acc$.
7. **Forenkle** (valgfritt, men pent):
   - $\varepsilon r = r$, $r|r = r$
   - $a^+b\,|\,b = a^*b$
   - $(a^*b)^*a^* = (a|b)^*$
   - $r r^* = r^+$
   - er alle tegn i alfabetet tillatt i en stjerne, er det $(a|b|\dots)^*$

> [!example] Eksamen 2025 (forkortet)
> Etter å fjerne $A$: løkker og piler blir $a^*b$ og $a^*c$.
> Etter $B$: $ini\to C$ og $C\to C$ blir $(a^*b)^*a^*c$.
> Etter $C$: $ini\to acc$ = $((a^*b)^*a^*c)^+$.
> Forenkle: $(a^*b)^*a^* = [ab]^*$, så $([ab]^*c)^+ = [abc]^*c$.

> [!tip] Sjekk svaret
> Test 3–4 korte strenger (en som skal aksepteres, en som ikke skal) både i automaten og i regex-en.
