---
aliases: [motsigelsesbevis, bevis ved motsigelse, reductio ad absurdum, indirekte bevis]
tags: [begrep, tema/01]
---
# Proof by contradiction (motsigelsesbevis)

> [!abstract] Kort sagt
> For å vise $P$: anta $\neg P$, og utled noe umulig (f.eks. $Q \land \neg Q$). Da må $P$ være sann.

## Mal
1. «Anta for motsigelse at $\neg P$.»
2. Gi navn til objektene antagelsen gir deg (f.eks. $a_0, b_0$).
3. Bruk definisjoner/gitte fakta til å utlede både $X$ og $\neg X$.
4. «Motsigelse, altså $P$.»

> [!example] Eksamen 2023, oppg. 6a (skissert)
> Vis at karakteriseringen «$a\ne b \land (a,b)\in R \Rightarrow (b,a)\notin R$» gir [[Antisymmetric|antisymmetri]].
> Anta at antisymmetri *ikke* gjelder: da finnes $a_0 \ne b_0$ med $(a_0,b_0)\in R$ og $(b_0,a_0)\in R$. Karakteriseringen gir $(b_0,a_0)\notin R$. Motsigelse.

## Se også
[[Proof techniques]] · [[Contrapositive]]
