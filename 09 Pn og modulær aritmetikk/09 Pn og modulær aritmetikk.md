---
tags: [kapittel, tema/09]
aliases: [Kapittel 9, Arithmetic in the multiplicative group of integers mod n]
---
# 9 · Aritmetikk i $P_n$ (multiplikativ gruppe mod $n$)

> [!info] Uke 43 · Grimaldi kap. 16.3–16.4 · Quiz 3 · Eksamen oppg. 9
> [[09 Øvingsoppgaver|Øvingsoppgaver]] · [[09 Eksamensoppgaver|Eksamensoppgaver]] · [[09 Cheatsheet|Cheatsheet]] · [[00 Hjem|Hjem]]

## Hva handler kapittelet om?
Regning mod $n$ ([[Congruence modulo n]]) med **multiplikasjon**. Problemet: ikke alle tall har en invers mod $n$. De som har det – de [[Coprime|innbyrdes primiske]] – danner gruppa [[Multiplicative group Pn|$P_n$]].

### Tre kjernespørsmål
1. **Hvor stor er $P_n$?** → [[Euler's totient function|$\varphi(n)$]]. Primtall: $p - 1$. To primtall: $(p-1)(q-1)$.
2. **Hva er inversen til $a$?** → [[Modular inverse|modulær invers]] via [[Extended Euclidean algorithm|utvidet Euklid]].
3. **Hva er $a^k\bmod n$?** → [[Modular exponentiation|modulær potens]], forkortet med [[Euler's theorem|Eulers teorem]] $a^{\varphi(n)}\equiv 1$ og [[Fermat's little theorem|Fermats lille teorem]].

### Anvendelse: RSA
[[RSA]] bruker alt over: $n = pq$, $\varphi(n) = (p-1)(q-1)$, privat nøkkel = invers av offentlig eksponent mod $\varphi(n)$.

## Metoder
- [[Oppskrift – Invers i Pn]]
- [[Oppskrift – Eulers phi]]
- [[Oppskrift – Fermat-test og modpotens]]
- [[Oppskrift – GCD, LCM og Bézout]]
- [[Oppskrift – RSA]]

## På eksamen
Oppgave 9: sannsynlighet for $x\in P_{pq}$ (2025), $\varphi$ av toerpotenser (2024), antall Bézout-løsninger (2023), vis at $P_5$ er syklisk (2022). 2021 hadde flere: $P_8$-tabell, invers med utvidet Euklid, entydighet av invers, $2257^3\bmod 5$ for hånd.

> [!casio] Kalkulator
> `GCD`, `MOD`, `MOD_Exp` → [[00 Casio-guide#Modulær regning]]
