---
tags: [oppskrift, tema/04]
aliases: [Minimere DFA visuelt, DFA-minimering steg for steg]
---
# Oppskrift – Minimere DFA (visuell gjennomgang)

[[00 Delprøve 2|← Delprøve 2]] · [[Oppskrift – Minimere DFA]] · [[04 Automater og regex]]

> [!tip] Hele metoden i ett bilde
> ![[dfa-minimering.png]]

## Stegene

| Steg | Hva du gjør |
| --- | --- |
| 1 | Les av automaten. Hver tilstand har **nøyaktig én** utgang per bokstav — tell pilene (tilstander × bokstaver) |
| 2 | Skriv transisjonstabellen. Ren avskrift, ingen tenking |
| 3 | Del i to grupper: aksepterende (A) og ikke-aksepterende (B) |
| 4 | Skriv tabellen på nytt med **gruppebokstav** i stedet for tilstandsnavn. Lik rad = blir sammen, ulik rad = splittes |
| 5 | Gjenta med de nye gruppene til en runde ikke splitter noe |
| 6 | Svar som mengde av mengder: `{ {H}, {G,J}, {E,Z,V} }` |

## Regelen i én setning

> To tilstander hører sammen hvis de på hver bokstav går til samme **GRUPPE** — ikke nødvendigvis til samme tilstand.

Det er dette som er hele trikset. `E → Z` og `Z → V` på `w` ser forskjellige ut, men begge lander i gruppe B, så E og Z er fortsatt like.

## Navnekonvensjon

Behold bokstaven på gruppene som **ikke** sprakk. Gi nye bokstaver til delene av den som sprakk.

```
Runde 1:  A = {G,J}        B = {H,E,Z,V}
Runde 2:  A = {G,J}        B = {E,Z,V}      C = {H}
```

Da ser du med én gang hva som faktisk endret seg mellom rundene.

> [!warning] Rader kan endre seg mellom runder
> H gikk fra (B, B) til (B, C) uten at noe var feil — H peker nå på seg selv i sin egen gruppe. Det eneste som teller er om radene er like **innad** i én gruppe.

> [!tip] Sjekk før du begynner
> - Tell pilene: antall tilstander × antall bokstaver. Stemmer det ikke, har du lest en pil feil
> - Fjern uoppnåelige tilstander først (de du aldri kommer til fra starttilstanden)
> - En gruppe med bare ett element kan aldri splittes — hopp over den

## Se også
- [[Oppskrift – Minimere DFA]] – kortversjon med Casio-triks
- [[Oppskrift – NFA til DFA]] · [[Oppskrift – NFA til regex]]
- [[00 Delprøve 2]]
