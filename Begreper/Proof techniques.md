---
aliases: [bevisteknikker, bevismetoder, direkte bevis, bevis ved tilfeller, proof by cases]
tags: [begrep, tema/01]
---
# Proof techniques (bevisteknikker)

> [!abstract] Kort sagt
> Verktøykassa for å vise at noe er sant – eller usant.

| Teknikk | Når du bruker den | Kjerne |
|---|---|---|
| **Direkte / by definition** | Påstanden følger rett fra definisjoner | Skriv ut definisjonen, regn |
| **Kjede av implikasjoner** | Logikkoppgaver | $A \Rightarrow B \Rightarrow C$ med navngitte regler |
| **Tilfeller (cases)** | Noe oppfører seg ulikt, f.eks. $n=0$ vs $n\ne 0$ | Dekk *alle* tilfeller |
| **Endelige tilfeller** | Små mengder / relasjoner | Sjekk alt |
| **[[Counterexample\|Moteksempel]]** | Motbevise en «for alle»-påstand | Ett eksempel holder |
| **[[Mathematical induction\|Induksjon]]** | «for alle $n$», strenger, rekursive strukturer | Base + steg |
| **[[Proof by contradiction\|Motsigelse]]** | Direkte er vanskelig | Anta negasjonen, finn selvmotsigelse |
| **[[Contrapositive\|Kontraposisjon]]** | $P\Rightarrow Q$ er vanskelig direkte | Vis $\neg Q \Rightarrow \neg P$ |

> [!example] Eksamen 2024 – «finn feilen i beviset»
> Påstand: $n + n = n\cdot n \Rightarrow n = 2$. Beviset deler på $n$.
> Feil: man kan ikke dele på $n$ når $n=0$. Riktig svar er $n = 0 \lor n = 2$, bevist med **tilfeller**.

## Se også
[[Axiom and theorem]] · [[Oppskrift – Peano-bevis]]
