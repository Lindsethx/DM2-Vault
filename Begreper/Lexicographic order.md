---
aliases: [leksikografisk ordning, ordbokordning, alfabetisk ordning, lexicographic]
tags: [begrep, tema/06]
---
# Lexicographic order (leksikografisk ordning)

> [!abstract] Kort sagt
> «Ordbok-ordning»: sammenlign første tegn; er de like, gå videre til neste. Er det ene ordet et prefiks av det andre, kommer det korteste først.

$s \preceq t$ hvis $s$ er et prefiks av $t$, eller ved første forskjellige posisjon $i$ er $s_i < t_i$.

## Partiell ordning? (øving 6)
- **Refleksiv:** $s$ er prefiks av seg selv ✔
- **Antisymmetrisk:** $s\preceq t$ og $t\preceq s$: finnes en første forskjell, kan ikke begge være mindre; ellers er de prefiks av hverandre ⇒ like lange ⇒ $s = t$ ✔
- **Transitiv:** sjekk tilfeller (prefiks/forskjell) ✔
- **Total?** Ja, **hvis** den underliggende tegnordningen er total – to ulike ord har alltid enten et prefiksforhold eller en første forskjell.

## Se også
[[Partial order]] · [[Total order]]
