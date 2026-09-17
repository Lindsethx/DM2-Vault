---
aliases: [derivasjon, avledning, utledning, leftmost derivation, venstreavledning]
tags: [begrep, tema/03]
---
# Derivation (derivasjon)

> [!abstract] Kort sagt
> En sekvens av strenger fra startsymbolet til en ferdig terminalstreng, der **hvert steg erstatter én ikke-terminal** med høyresiden av en regel.

## Definisjon
Første streng = startsymbolet. Hvert neste steg bruker én regel $(lhs, rhs)$. Siste streng har bare terminaler.

> [!example] Grammatikk `E → 'id' | 'num' | E O E | '(' E ')' | S E`, `O → '*' | '+' | '-' | '/'`
> Streng: `1+2*3`
> $$E \to E\,O\,E \to \text{1}\,O\,E \to \text{1+}E \to \text{1+}E\,O\,E \to \text{1+2}\,O\,E \to \text{1+2*}E \to \text{1+2*3}$$

## Tips
- Start med regelen som gir **toppstrukturen** (det som deler strengen på øverste nivå).
- Én ikke-terminal per steg – ikke hopp over.
- Understrek gjerne hvilken ikke-terminal du erstatter.
- Gitt et [[Syntax tree|syntakstre]]: gå gjennom treet og erstatt én node om gangen (venstre-først er enklest).

> [!warning] Flere derivasjoner ≠ tvetydighet
> To derivasjoner kan gi **samme tre** (bare ulik rekkefølge). Tvetydighet krever to *forskjellige trær*. Se [[Ambiguity]].

## Se også
[[Syntax tree]] · [[Oppskrift – Derivasjon og syntakstre]]
