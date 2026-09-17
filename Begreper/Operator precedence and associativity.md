---
aliases: [presedens, assosiativitet, operatorpresedens, egendefinert presedens, venstreassosiativ, høyreassosiativ]
tags: [begrep, tema/01]
---
# Operator precedence and associativity

> [!abstract] Kort sagt
> - **Presedens**: hvilken operator binder sterkest (regnes først).
> - **Assosiativitet**: hvordan like operatorer grupperes – fra venstre $((a-b)-c)$ eller høyre $(a-(b-c))$.

## Quiz-oppskrift (egendefinerte regler)
1. Finn operatoren med **høyest** presedens og sett parenteser rundt dens «bobler».
2. Står flere *like* operatorer etter hverandre, bruk assosiativiteten:
   - venstre-til-høyre: $a \circ b \circ c = (a\circ b)\circ c$
   - høyre-til-venstre: $a \circ b \circ c = a \circ (b \circ c)$
3. Gjenta med neste presedensnivå.
4. «/» som heltallsdivisjon → rund ned. Deling på 0 → udefinert.

> [!example] Eksempel
> $11 + 1 - 1 - 1$, der «−» har høyere presedens enn «+» og er **høyreassosiativ**:
> $1 - (1 - 1) = 1$, så $11 + 1 = 12$.

## Kobling til grammatikker
Presedens og assosiativitet er nøyaktig det en *entydig* grammatikk koder inn: `E → E '+' T | T` gir venstreassosiativ $+$, og `T` binder sterkere. Se [[Ambiguity]].

## Se også
[[Oppskrift – Egendefinert presedens]] · [[Syntax tree]]
