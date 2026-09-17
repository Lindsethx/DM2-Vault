---
tags: [oppskrift, tema/01]
---
# Oppskrift – Bevis med logiske inferenser

**Brukes på:** eksamen oppg. 1b. Se [[Inference rules]] og [[Logical equivalence]].

## Steg
1. **Fjern $\Rightarrow$** med $A\Rightarrow B\equiv\neg A\lor B$ (på arket kalt «contraposition»).
2. **Skyv negasjoner innover** med [[De Morgan's laws|De Morgan]] og dobbel negasjon.
3. **Forenkle** med kommutativitet, assosiativitet, idempotens.
4. **Er målet $\Leftrightarrow$?** Vis begge retninger separat, og avslutt med «definition of ⇔».
5. **Er målet $\Rightarrow$?** Start fra venstresiden og jobb mot høyresiden. Typiske avsluttende steg:
   - fjerne ting: *conjunctive simplification* $(A\land B)\Rightarrow A$
   - legge til ting: *disjunctive amplification* $A\Rightarrow(A\lor B)$
6. **Én regel per linje**, navngitt til høyre.

## Mønster fra eksamen 2025
Mål: $[(\neg p\lor\neg q)\Rightarrow(p\land q\land r)]\Leftrightarrow(p\land q)$
$$\begin{aligned}P_3 &\equiv\neg(\neg p\lor\neg q)\lor(p\land q\land r) && \text{contraposition}\\ &\equiv(\neg\neg p\land\neg\neg q)\lor(p\land q\land r) && \text{De Morgan}\\ &\equiv(p\land q)\lor(p\land q\land r) && \text{double negation}\end{aligned}$$
- ($\Rightarrow$) $(p\land q)\lor(p\land q\land r)\Rightarrow(p\land q)\lor(p\land q)\equiv p\land q$ (conj. simpl., idempotence)
- ($\Leftarrow$) $p\land q\Rightarrow(p\land q)\lor(p\land q\land r)$ (disj. ampl.)
- Kombiner: definition of ⇔ ∎

> [!tip] Sjekk målet før du starter
> Lag en rask [[Truth table|sannhetstabell]] (eller bruk Casio-lister) for å se at påstanden faktisk stemmer og for å se *hvilke* variabler som betyr noe. I eksempelet over forsvinner $r$ helt – det sier deg at du må kvitte deg med $r$-leddet.
