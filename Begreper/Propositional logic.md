---
aliases: [utsagnslogikk, proposisjonslogikk, proposition, utsagn, well-formed formula]
tags: [begrep, tema/01]
---
# Propositional logic (utsagnslogikk)

> [!abstract] Kort sagt
> Logikk med **utsagn** (propositions) som enten er sanne eller usanne, bundet sammen med [[Logical connectives|konnektiver]] $\neg, \land, \lor, \Rightarrow, \Leftrightarrow$.

## Syntaks (hva er en lovlig formel?)
Kurset definerer det rekursivt:
1. En utsagnsvariabel ($p$, $q$, $r$, …) er en formel.
2. Hvis $A$ er en formel, er $\neg A$ en formel.
3. Hvis $A$ og $B$ er formler, er $(A \land B)$, $(A \lor B)$ og $(A \Rightarrow B)$ formler.

Dette er et eksempel på en [[Recursive definition|rekursiv definisjon]] – samme mønster som i [[Grammar|grammatikker]].

## Semantikk (hva betyr formelen?)
Gi hver variabel verdien T eller F, og regn ut innenfra og ut med [[Truth table|sannhetstabeller]].

## To måter å bevise en påstand på (eksamen oppgave 1)
1. **[[Truth table|Sannhetstabell]]** – sjekk alle $2^n$ kombinasjoner.
2. **[[Inference rules|Logiske inferenser]]** – omform steg for steg med navngitte regler.

## Se også
[[Predicate logic]] · [[Tautology]] · [[Logical equivalence]] · [[Oppskrift – Sannhetstabell]]
