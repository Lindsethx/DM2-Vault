---
tags: [eksamen, tema/06]
---
# 6 · Eksamensoppgaver – Relasjoner

[[06 Relasjoner|← Teori]] · [[06 Øvingsoppgaver|Øvingsoppgaver]] · [[06 Cheatsheet|Cheatsheet]]

**Metode for alle:** [[Oppskrift – Relasjonsegenskaper]]

## 2025 – Oppgave 6: $aRb\iff 2\mid(a+b)$ på $\mathbb N$
(a) refleksiv (b) symmetrisk (c) antisymmetrisk (d) transitiv (e) ekvivalens (f) ordning?

> [!tip]- Hint
> Transitiv: skriv $a + b = 2n$, $b + c = 2m$ og legg sammen.

> [!success]- Løsning
> (a) ✔ $a + a = 2a$ (b) ✔ $a + b = b + a$ (c) ✘ $1R3$, $3R1$, $1\ne3$
> (d) ✔ $a + c = 2n + 2m - 2b = 2(n + m - b)$
> (e) Ekvivalensrelasjon (f) Ikke ordning (ikke antisymmetrisk)

## 2024 – Oppgave 6: $a\mid b$ på $\mathbb N$
> [!tip]- Hint
> Antisymmetri: $an = b$, $bm = a$ ⇒ $bmn = b$. Del i tilfellene $b = 0$ og $b\ne 0$.

> [!success]- Løsning
> (a) ✔ $a\cdot 1 = a$ (b) ✘ $2\mid 4$, $4\nmid 2$
> (c) ✔ $b = 0$: $a = bm = 0 = b$. $b\ne0$: $mn = 1\Rightarrow m = n = 1\Rightarrow a = b$.
> (d) ✔ $an = b$, $bm = c\Rightarrow a(nm) = c$
> (e) Ikke ekvivalens. **Partiell ordning.** Ikke total ($2\nmid 3$, $3\nmid 2$).

## 2023 – Oppgave 6: to definisjoner av antisymmetri
Def: $(a,b)\in R\land(b,a)\in R\Rightarrow a = b$. Ch: $a\ne b\land(a,b)\in R\Rightarrow(b,a)\notin R$. Vis at de er ekvivalente.

> [!tip]- Hint
> (a) Ch ⇒ Def: motsigelse. (b) Def ⇒ Ch: kontraposisjon av Def + $X\Rightarrow Y\equiv\neg X\lor Y$.

> [!success]- Løsning
> **(a)** Anta Ch og at Def feiler: finnes $a_0\ne b_0$ med $(a_0,b_0),(b_0,a_0)\in R$. Ch gir $(b_0,a_0)\notin R$. Motsigelse.
> **(b)** Anta Def. Ta $a_0\ne b_0$ med $(a_0,b_0)\in R$. Kontraposisjon av Def: $a_0\ne b_0\Rightarrow(a_0,b_0)\notin R\lor(b_0,a_0)\notin R$. Siden $(a_0,b_0)\in R$: disjunktiv syllogisme gir $(b_0,a_0)\notin R$.

## 2022 – Oppgave 6: $(a,b)\doteq(c,d)\iff ab = cd$
(a) Bevis ekvivalensrelasjon. (b) Hvor mange klasser?

> [!success]- Løsning
> (a) Arver refleksiv/symmetrisk/transitiv fra $=$ (se tips i [[Equivalence relation]]).
> (b) Én klasse per mulig produkt. Alle $n = n\cdot 1$ → tellbart uendelig mange ($\aleph_0$).

## 2021 – Oppgave 11: $(a,b)\le_2(c,d)\iff a\le c\land b\le d$
Bevis partiell ordning.

> [!success]- Løsning
> Hver egenskap følger komponentvis fra at $\le$ på tall er refleksiv, antisymmetrisk og transitiv. (Antisymmetri: $a\le c\le a\Rightarrow a = c$, tilsvarende $b = d$.)

## 2021 – Oppgave 12: partisjoner 10..40 etter antall primfaktorer
> [!success]- Løsning
> Se tabellen i [[Oppskrift – Ekvivalensklasser og partisjon]].
