---
tags: [kapittel, tema/01]
aliases: [Kapittel 1, Concepts Logic Proofs]
---
# 1 · Konsepter, logikk og bevis

> [!info] Uke 34 · Grimaldi kap. 2–3 · Quiz 1 · Eksamen oppg. 1
> [[01 Øvingsoppgaver|Øvingsoppgaver]] · [[01 Eksamensoppgaver|Eksamensoppgaver]] · [[01 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Dette er grunnmuren for resten av kurset: **språket** vi skriver matematikk i, og **reglene** for hva som teller som et bevis.

Kapittelet har fire deler:

### 1. Mengder
En [[Set|mengde]] er en pose med ting. Det du må kunne skille skarpt mellom er [[Element of|element av]] ($\in$ – «ligger direkte i posen») og [[Subset|delmengde]] ($\subseteq$ – «alt i denne posen ligger også i den andre»). Quizene elsker nøstede mengder som $\{\{3\}\}$. Tell krøllparenteser!

Relatert: [[Proper subset]] · [[Power set]] · [[Empty set]] · [[Union and intersection]]

### 2. Utsagnslogikk
[[Propositional logic|Utsagnslogikk]] handler om utsagn som er sanne eller usanne, bundet sammen med [[Logical connectives|operatorer]]. Den vanskeligste er [[Implication|implikasjon]]: $p\Rightarrow q$ er bare usann når $p$ er sann og $q$ usann.

Du beviser noe på to måter:
- med [[Truth table|sannhetstabell]] – sjekk alle rader
- med [[Inference rules|inferensregler]] – omform steg for steg med navngitte regler, typisk [[De Morgan's laws|De Morgan]], $A\Rightarrow B\equiv\neg A\lor B$ og [[Contrapositive|kontraposisjon]]

Relatert: [[Biconditional]] · [[Tautology]] · [[Logical equivalence]]

### 3. Predikatlogikk
[[Predicate logic|Predikatlogikk]] legger til variabler og [[Quantifiers|kvantorer]]. Viktigste innsikt: **rekkefølgen** på $\forall$ og $\exists$ endrer betydningen.

### 4. Bevis og Peano-tall
Et [[Axiom and theorem|teorem]] bevises fra aksiomer med [[Proof techniques|bevisteknikker]]. [[Peano axioms|Peano-aksiomene]] bygger de naturlige tallene fra $0$ og [[Successor function|$s(n)$]], og [[Peano arithmetic|Peano-aritmetikk]] definerer $+$, $\cdot$ og potens rekursivt. Eksamen ber deg bevise enkle ting som $3n = n+n+n$ – **kun** med definisjonene.

Relatert: [[Proof by contradiction]] · [[Counterexample]] · [[Operator precedence and associativity]]

## Metoder
- [[Oppskrift – Sannhetstabell]]
- [[Oppskrift – Bevis med inferensregler]]
- [[Oppskrift – Element eller delmengde]]
- [[Oppskrift – Peano-bevis]]
- [[Oppskrift – Egendefinert presedens]]

## På eksamen
Oppgave 1 er nesten alltid én av:
- bevis et logisk teorem med **sannhetstabell** og med **inferenser** (2022, 2025)
- **Peano-bevis** direkte (2023)
- **finn feilen** i et bevis (2024)

> [!casio] Kalkulator i dette kapittelet
> - Sannhetstabeller med lister i STAT → [[00 Casio-guide#Sannhetstabeller med lister]]
> - Mengder av multipler: `LCM(x,y)` → [[00 Casio-guide#GCD, LCM og rest]]
