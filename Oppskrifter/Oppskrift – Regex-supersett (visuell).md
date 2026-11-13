---
tags: [oppskrift, tema/04]
aliases: [Accepts at least the same words, Regex supersett, Supersett av regex]
---
# Oppskrift – Regex-supersett («accepts at least the same words»)

[[00 Delprøve 2|← Delprøve 2]] · [[Regular expression]] · [[04 Automater og regex]]

> [!tip] Hele ideen i ett bilde
> ![[regex-supersett.png]]

## Regelen

> Alternativets mengde må **inneholde** ex sin mengde. Å godta mer er lov — å mangle noe er dødelig.

Alternativet trenger altså **ikke** samme symbol som ex.

## Hva hvert symbol tillater

| Symbol | Antall | Er 0 lov? | Er 2+ lov? |
| --- | --- | --- | --- |
| (ingen symbol) | nøyaktig 1 | ❌ | ❌ |
| `?` | 0 eller 1 | ✅ | ❌ |
| `+` | 1, 2, 3, … | ❌ | ✅ |
| `*` | 0, 1, 2, 3, … | ✅ | ✅ |

## Hvilke symboler dekker hvilke krav

Dette er tabellen å pugge. Den snur intuisjonen:

| Står i ex | Må dekkes | Alternativer som klarer det |
| --- | --- | --- |
| ingen symbol | bare 1 | `?`, `+`, `*` — **alle tre** |
| `?` | 0 og 1 | `?` og `*` |
| `+` | 1, 2, 3, … | `+` og `*` |
| `*` | 0, 1, 2, 3, … | **bare `*`** |

> [!warning] Løst symbol i ex = strengt krav til alternativet
> `?` er det strengeste symbolet i seg selv (færrest ord), men det er `*` i ex som gir det vanskeligste kravet — fordi `*` ber om både null og uendelig mange, og bare `*` leverer begge.

> [!tip] Et ledd uten symbol i ex er gratis
> Krever ex nøyaktig 1, inneholder alle tre symbolene 1. Da begrenser det leddet ingenting, og hele avgjørelsen ligger i de andre leddene. Se etter hvilke ledd som faktisk **har** symbol — de er de eneste som skiller.

## Framgangsmåte

1. **Forenkle ex.** Doble symboler kollapser: `x++` = `x+`, `[A-J]??` = `[A-J]?`, `z**` = `z*`
2. **Les av hvert ledd** i ex: hvilke antall krever det?
3. **Slå opp i tabellen over** hvilke symboler som dekker kravet, ledd for ledd
4. **Kombiner.** Et alternativ er riktig hvis *hvert* ledd dekker sitt krav

> [!example] Fasit fra forsøk
> | ex | forenklet | Riktige alternativer |
> |---|---|---|
> | `z++[A-J]??` | `z+[A-J]?` | `z+[A-J]?`, `z*[A-J]?`, `z*[A-J]*`, `z+[A-J]*` |
> | `y[a-j]**` | `y[a-j]*` | `y+[a-j]*`, `y*[a-j]*`, `y?[a-j]*` |
> | `[a-j]x++` | `[a-j]x+` | `[a-j]?x+`, `[a-j]*x+`, `[a-j]+x+`, `[a-j]?x*`, `[a-j]*x*`, `[a-j]+x*` |
> | `[A-J]*X??` | `[A-J]*X?` | `[A-J]*X?`, `[A-J]*X*` |
>
> Merk den siste: `*` på bokstavdelen gjør at bare `*` overlever der, så det blir bare to riktige.

> [!warning] De to vanligste feilene
> 1. **Å tro at alternativet må ha samme symbol som ex.** `*` er løsere enn `+`, og løsere er alltid lov.
> 2. **Å stryke `?` når ex krever nøyaktig 1.** `?` betyr *null eller én* — den inneholder 1, og det er alt som trengs.

## Alternativ metode: testord

Går like bra, og er raskere hvis du har få alternativer. Lag 2–3 ord i ytterkantene av L(ex):

- det korteste lovlige ordet
- ett med gjentakelse
- ett uten den valgfrie delen

Kjør dem gjennom hvert alternativ. Ett ord som feiler er nok til å stryke.

## Se også
- [[00 Delprøve 2#2. Hvilke regex aksepterer minst det samme]]
- [[00 Delprøve 2#1. Regex fra eksempler (de fire boksene)]] – motsatt oppgave, samme symboler
- [[Regular expression]] · [[Oppskrift – Regex til NFA]]
