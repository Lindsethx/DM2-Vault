---
aliases: [kontekstfri grammatikk, CFG, type 2, kontekstfri]
tags: [begrep, tema/03]
---
# Context-free grammar (kontekstfri grammatikk)

> [!abstract] Kort sagt
> Alle regler har **én ikke-terminal** på venstresiden: $A \to \gamma$. Kan beskrive nøstede strukturer (parenteser, $a^n b^n$).

> [!example] $a^n b^m c^n$ (øving 3)
> ```
> S → 'a' S 'c' | B
> B → 'b' B | ε
> ```
> $S$ legger til et a og et c samtidig (så de matcher), og $B$ fyller inn b-ene i midten.

> [!example] $a^n b^n c^n$ – ikke kontekstfri
> Du må matche **tre** blokker samtidig. Med én stakk kan du bare sjekke én sammenligning. Språket er type 1.

## Se også
[[Chomsky hierarchy]] · [[Right-regular grammar]]
