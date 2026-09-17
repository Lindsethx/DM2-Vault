---
tags: [oppskrift, tema/05]
---
# Oppskrift – Er koden en korrekt implementasjon?

**Brukes på:** eksamen 2022, 2023, 2025 oppg. 5. Se [[Refinement]] og [[Refinement rules]].

## Steg
Spesifikasjon: $\{pre_S\}\ v := v'\mid rel_S$. Kode: $\{pre_K\}\ \dots$
1. **Sjekk forkrav:** gjelder $pre_S\Rightarrow pre_K$?
   - Nei → **ikke korrekt**. Moteksempel: en verdi som oppfyller $pre_S$ men ikke $pre_K$.
2. **Sjekk etterkrav:** gjelder $pre_S\land rel_K\Rightarrow rel_S$? Test hver del av $rel_S$ separat.
   - Nei → **ikke korrekt**. Moteksempel: konkret $x$ der kodens resultat bryter $rel_S$. **Prøv små verdier innenfor koden sin pre: 0, 1, 2.**
3. **Sjekk rammen:** endrer koden færre variabler? Da er $x' = x$ implisitt for resten.
4. **Er sekvensiell kode brukt for parallell spesifikasjon?** Sjekk med konkrete tall ([[Sequential vs parallel assignment]]).
5. **Korrekt → navngi regler:**
   - forkrav svakere → **Wep**
   - etterkrav sterkere → **Str**
   - mindre ramme → **Str** (legg til $x'=x$) + **Fra**
   - til slutt relasjon → kode → **Ass**
   - tilfeller → **InI**

> [!example] Eksamen 2025 – spes: `{x >= 30} x,y := x',y' | y' >= 0 ∧ y' < x ∧ 0 = (x-y') mod 3`
> | Kode | Korrekt? | Begrunnelse |
> |---|---|---|
> | `{x>=0} y:=y' \| y'=x-3` | ✘ | *Kodens* pre tillater $x=2$ → $y' = -1$ bryter $y'\ge0$ |
> | `{x>=3} y:=y' \| y'=x-3` | ✔ | Wep ($x\ge30\Rightarrow x\ge3$), Str ($y'=x-3\Rightarrow$ alle tre), Str+Fra for $x'=x$ |
> | `{x>=0} y:=y' \| y'=x mod 3` | ✘ | $x = 2$ → $y' = 2\not< 2$ |
> | `{x>=3} y:=y' \| y'=x mod 3` | ✔ | Wep, Str ($y'\in\{0,1,2\}<3\le x$, og $x - y'\equiv 0$), Str+Fra |

> [!warning] Merk logikken i løsningsforslaget
> Løsningsforslaget for (a) og (c) bruker $x = 2$, som *ikke* oppfyller spesifikasjonens $x\ge30$. For $x\ge 30$ oppfører (a) og (c) seg faktisk riktig. Sensor ser altså på om **kodens egen kontrakt** ($\{pre_K\}$ + relasjon) holder etterkravet for hele $pre_K$ – dvs. bevisforpliktelsen $pre_K\land rel_K\Rightarrow rel_S$.
> Formelt kan man argumentere for at (a) og (c) er korrekte (Str med $pre_S$ først, så Wep). Skriv svaret slik løsningsforslaget gjør, men nevn gjerne nyansen i én setning – det viser forståelse.
