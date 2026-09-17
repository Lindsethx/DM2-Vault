---
aliases: [mengde, mengder, sett]
tags: [begrep, tema/01]
---
# Set (mengde)

> [!abstract] Kort sagt
> En mengde er en samling *forskjellige* objekter. Rekkefølge og duplikater spiller ingen rolle: $\{1,2\} = \{2,1\} = \{1,1,2\}$.

## Definisjon
En mengde skrives med krøllparenteser. Objektene kalles **elementer**. To mengder er like hvis de har nøyaktig de samme elementene.

Syntaks fra kurset:
- $\emptyset$ er en mengde ([[Empty set|tom mengde]]).
- $\{T_1, \dots, T_n\}$ er en mengde (liste opp elementene).
- $\{x \in T : P(x)\}$ er en mengde (alle $x$ i $T$ som oppfyller $P$) – *set-builder*.
- $A \cup B$ og $A \cap B$ er mengder ([[Union and intersection]]).
- $A \in B$, $A \subseteq B$ og $A = B$ er logiske formler (sanne eller usanne).

## Intuisjon
Tenk på en mengde som en **pose**. Elementene er tingene som ligger *direkte* i posen. En pose kan ligge inni en annen pose – da er den *ene posen* et element, ikke tingene inni den.

> [!example] Eksempel
> $S = \{1, \{2\}, \{1,2\}\}$ har **3** elementer: $1$, $\{2\}$ og $\{1,2\}$. Tallet $2$ er *ikke* et element i $S$ – det ligger bare inni andre poser.

## Se også
[[Element of]] · [[Subset]] · [[Power set]] · [[01 Logikk og bevis]]
