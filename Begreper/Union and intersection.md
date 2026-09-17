---
aliases: [union, snitt, intersection, "∪", "∩", mengdeoperasjoner, differanse]
tags: [begrep, tema/01]
---
# Union and intersection (union og snitt)

> [!abstract] Kort sagt
> - **Union** $A \cup B$: alt som er i $A$ **eller** $B$ (eller begge).
> - **Snitt** $A \cap B$: det som er i **både** $A$ og $B$.
> - **Differanse** $A \setminus B$: det som er i $A$ men ikke i $B$.

## Definisjon
$$A \cup B = \{x : x \in A \lor x \in B\} \qquad A \cap B = \{x : x \in A \land x \in B\}$$

Legg merke til koblingen til logikk: $\cup$ ↔ $\lor$, $\cap$ ↔ $\land$.

## Quiz-klassiker: mengder av multipler
La $\{x \cdot n \mid n \in \mathbb{N}\}$ være alle multipler av $x$.
- **Snitt:** $\{x n\} \cap \{y n\} = \{\operatorname{lcm}(x,y)\cdot n\}$ – gjelder alltid. Se [[LCM]].
- **Union:** hvis $x \mid y$ er alle multipler av $y$ allerede multipler av $x$, så $\{xn\} \cup \{yn\} = \{xn\}$. Hvis ingen deler den andre, kan unionen *ikke* skrives på denne formen.

> [!example] Eksempel
> - $\{4n\} \cap \{6n\} = \{12n\}$ fordi $\operatorname{lcm}(4,6)=12$.
> - $\{8n\} \cup \{48n\} = \{8n\}$ fordi $8 \mid 48$.

> [!casio] Casio
> `LCM(4,6)` gir 12 direkte. Se [[00 Casio-guide#GCD, LCM og rest|Casio-guide]].

## Se også
[[Set]] · [[Logical connectives]] · [[Divisibility]]
