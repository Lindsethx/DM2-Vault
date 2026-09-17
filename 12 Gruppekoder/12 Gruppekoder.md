---
tags: [kapittel, tema/12]
aliases: [Kapittel 12, Coding theory and group codes]
---
# 12 · Kodeteori og gruppekoder

> [!info] Uke 46 · Grimaldi kap. 16.7–16.8 · Quiz 4 · Eksamen oppg. 11–12
> [[12 Øvingsoppgaver|Øvingsoppgaver]] · [[12 Eksamensoppgaver|Eksamensoppgaver]] · [[12 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Kapittel 11 + gruppeteori. Når kodeordene danner en **undergruppe** av $(\mathbb Z/2)^n$ – en [[Group code|gruppekode]] – blir alt mye enklere.

### Generatormatrisen
$E(w) = w\cdot G$ med en [[Generator matrix|generatormatrise]] $G = [I_k\mid A]$. Da er koden automatisk en gruppekode, og
$$d_{min} = \text{minste vekt av et ikke-null kodeord}$$

### Paritetssjekkmatrisen og syndromet
$H = [A^T\mid I_{n-k}]$ er [[Parity check matrix|paritetssjekkmatrisen]]. For en mottatt streng $r$ er [[Syndrome|syndromet]] $S = Hr^T$:
- $S = 0$ ⟺ $r$ er et kodeord
- $S$ avhenger bare av feilen $e$, ikke av kodeordet

### Nøkkelinnsikt: kolonnene i $H$
Syndromet til en feil i bit $i$ er kolonne $i$ i $H$.
- Alle kolonner ≠ 0 → alle 1-bits-feil **oppdages**
- Alle kolonner ≠ 0 **og ulike** → alle 1-bits-feil kan **rettes**

### Dekoding med sideklasseledere
[[Coset leader decoding]]: strengene deles i $2^{n-k}$ [[Coset|sideklasser]] (Lagrange!). Én per syndrom. Velg lederen med minst vekt som «mest sannsynlig feil».

## Metoder
- [[Oppskrift – Kodeord og d_min]]
- [[Oppskrift – Paritetsmatrise og syndrom]]
- [[Oppskrift – Konstruere G med dmin 3]]

## På eksamen
- **Oppgave 11:** finn $d_{min}$ fra $G$ og svar på oppdage/rette (2023, 2025), konstruer $G$ som retter 1-bits-feil (2024), finn $G$ fra formler (2022).
- **Oppgave 12:** syndrom og «er $r$ et kodeord?» (2025), syndromer for vekt-1-feil og rette/oppdage (2023), sideklasseledere med Lagrange (2024), konstruer $G$ som oppdager 2 feil (2022).

> [!casio] Kalkulator
> Matriseprodukt for kodeord og syndromer → [[00 Casio-guide#Kodeteori]]
