---
aliases: [kontraposisjon, kontrapositiv, bevis ved kontraposisjon]
tags: [begrep, tema/01]
---
# Contrapositive (kontraposisjon)

> [!abstract] Kort sagt
> Kontraposisjonen av $A \Rightarrow B$ er $\neg B \Rightarrow \neg A$. De er **logisk ekvivalente**.

## Slik lager du den – to steg
1. **Neger** begge sider.
2. **Bytt plass** (B-siden kommer først).

> [!warning] Vanligste feil
> Å bare negere begge sider uten å bytte plass gir $\neg A \Rightarrow \neg B$ – det er *inversen*, som **ikke** er ekvivalent.

> [!example] Eksempel (quiz-stil)
> $(p \Rightarrow q) \Rightarrow (\neg s \Rightarrow t)$
> - $A = p\Rightarrow q$, så $\neg A = p \land \neg q$
> - $B = \neg s \Rightarrow t$, så $\neg B = \neg s \land \neg t$
> - Kontraposisjon: $(\neg s \land \neg t) \Rightarrow (p \land \neg q)$

## Som bevisteknikk
Vil du vise «hvis $n^2$ er partall, er $n$ partall», er det lettere å vise «hvis $n$ er oddetall, er $n^2$ oddetall».

## Se også
[[Implication]] · [[Proof techniques]] · [[De Morgan's laws]]
