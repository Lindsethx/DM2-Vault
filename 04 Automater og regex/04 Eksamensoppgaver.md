---
tags: [eksamen, tema/04]
---
# 4 · Eksamensoppgaver – Automater og regex

[[04 Automater og regex|← Teori]] · [[04 Øvingsoppgaver|Øvingsoppgaver]] · [[04 Cheatsheet|Cheatsheet]]

> [!info] Figurer
> Automatene er tegnet i eksamens-PDF-ene. Her er metode, hint og resultat.

## 2025 – Oppgave 4: NFA → regex
NFA med $A$ (start), $B$, $C$ (slutt) over $\{a,b,c\}$. Fra alle tilstander går $a$ til $A$, $b$ til $B$, $c$ til $C$.

**Metode:** [[Oppskrift – NFA til regex]]

> [!tip]- Hint
> Etter at du fjerner $A$, blir alle $b$-piler $a^*b$ og alle $c$-piler $a^*c$. Tenk på hva automaten faktisk aksepterer: den er i $C$ ⟺ siste tegn var c.

> [!success]- Løsning
> 1. Normaliser: $ini\xrightarrow{\varepsilon}A$, $C\xrightarrow{\varepsilon}acc$.
> 2. Fjern $A$: piler til $B$ blir $a^*b$, piler til $C$ blir $a^*c$ (fra $ini$, $B$ og $C$).
> 3. Fjern $B$: $ini\to C$ og $C\to C$ blir $(a^*b)^+a^*c\mid a^*c = (a^*b)^*a^*c$.
> 4. Fjern $C$: $ini\to acc$: $((a^*b)^*a^*c)^+$.
> 5. Forenkle: $(a^*b)^*a^* = [ab]^*$ → $([ab]^*c)^+ = [abc]^*c$.

## 2024 – Oppgave 4: regex → høyreregulær grammatikk
$0^*1\mid 1?0\mid(01)^+$ som 4-tuppel.

**Metode:** [[Oppskrift – Grammatikk og NFA]]

> [!success]- Løsning (løsningsforslagets variant)
> NFA: $A\xrightarrow{\varepsilon}B, E, H$. $B\xrightarrow{0}C$, $B\xrightarrow{\varepsilon}C$, $C\xrightarrow{\varepsilon}B$, $C\xrightarrow{1}D$ ($D$ slutt). $E\xrightarrow{1}F$, $F\xrightarrow{\varepsilon}E$, $F\xrightarrow{0}G$ ($G$ slutt). $H\xrightarrow{0}I$, $I\xrightarrow{1}J$, $J\xrightarrow{\varepsilon}H$ ($J$ slutt).
> $G = (\{0,1\},\{A,\dots,J\},A,\{(A,B),(A,E),(A,H),(B,0C),(B,C),(C,1D),(C,B),(D,),(E,1F),(F,E),(F,0G),(G,),(H,0I),(I,1J),(J,),(J,H)\})$
>
> > [!warning] Sjekk selv
> > Slik reglene står, kan $E$-grenen lese flere 1-ere ($110$ aksepteres), og den mangler en ε-vei for at 1-eren er valgfri (strengen $0$ aksepteres ikke). Trolig er ε-pila tegnet $E\to F$ i figuren. Riktig: $(E, 1F), (E, F), (F, 0G), (G, )$. Flere riktige svar finnes – det viktige er at språket blir riktig.

## 2023 – Oppgave 4: NFA → DFA → minimer
NFA med start 1, ε til 2, 4, 6, 8; slutt-typer Acc1 (3, 9) og Acc2 (5, 7).

**Metode:** [[Oppskrift – NFA til DFA]] · [[Oppskrift – Minimere DFA]]

> [!success]- Løsning
> DFA: $A = \{1,2,4,6,8\}$, $B = \{2,3,8,9\}$ (Acc1), $C = \{4,5,6,7\}$ (Acc2), $D = \{8,9\}$ (Acc1), $E = \{6,7\}$ (Acc2).
> Overganger: $A\xrightarrow1B$, $A\xrightarrow2C$, $B\xrightarrow1B$, $B\xrightarrow2D$, $C\xrightarrow1E$, $C\xrightarrow2C$, $D\xrightarrow{1,2}D$, $E\xrightarrow{1,2}E$.
> Minimering: $\{A\}, \{B,D\}, \{C,E\}$ – ingen splitt → 3 tilstander $A$, $BD$, $CE$.

## 2022 – Oppgave 4: NFA → regex
NFA over $\{a,b\}$ med $A$ (start), $B$, $C$, $D$ (slutt) og flere ε-piler.

> [!success]- Løsning
> Etter å fjerne $A$, $B$, $C$, $D$ får man $(a\mid b?(ab)^*(b\mid aa))^+$, som forenkles til $(a|b)^+$: $a$ og $b$ er begge spesialtilfeller, og alle strenger av $a$ og $b$ kan bygges av dem. Det er lov å stoppe før forenklingen.

## 2021 – Oppgave 5: NFA → DFA → minimer
Tre token-typer Acc1 > Acc2 > Acc3.

> [!success]- Løsning
> DFA: $a = \{A,B,D,F,G,I\}$, $b$ (Acc1), $c$ (Acc2), $d = \{F,G,K,I,J,L\}$ (Acc3), $e = \{F,G,H,K,I,L\}$ (Acc3).
> Minimering: $d$ og $e$ har samme type og går til samme grupper ($1\to e$, $2\to d$) → slås sammen. Resultat: $a$, $b$, $c$, $de$.

## 2021 – Oppgave 6: NFA → regex
> [!success]- Løsning
> Etter eliminering: $a^+\mid(\varepsilon\mid aa^+)(b\mid b?a^+)^*b?a^*$. Forenklet: $(a|b)^*$.

## 2021 – Oppgave 7: Turingmaskin
Flytt lesehodet fra første til siste 1 i en sammenhengende blokk av 1-ere.

> [!success]- Løsning
> | Tilstand | Leser | Skriver | Flytt | Neste |
> |---|---|---|---|---|
> | 0 | 1 | 1 | R | 0 |
> | 0 | 0 | 0 | L | stop |

## 2021 – Oppgave 8: watchdog for løkker
> [!success]- Løsning
> Mulig: endelig mange tilstander → gjentatt tilstand = løkke. Men spør firmaet om noen løkker er ønsket. Se [[Halting problem]].
