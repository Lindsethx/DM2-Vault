---
aliases: [paritetssjekkmatrise, paritetsmatrise, H, H = [A^T|I], parity-check matrix, kontrollmatrise]
tags: [begrep, tema/12]
---
# Parity check matrix $H$

> [!abstract] Kort sagt
> Hvis $G = [I_k\mid A]$, er $H = [A^T\mid I_{n-k}]$, en $(n-k)\times n$-matrise. Den oppfyller $G H^T = 0$, og $r$ er et kodeord ⟺ $H r^T = 0$.

## Slik lager du $H$
1. Skriv $G = [I_k\mid A]$ og plukk ut $A$ ($k\times(n-k)$).
2. Transponer: $A^T$ ($(n-k)\times k$).
3. Legg til identitet: $H = [A^T\mid I_{n-k}]$.

> [!example] Eksamen 2025
> $G = \begin{pmatrix}1&0&0&1&0\\0&1&0&0&1\\0&0&1&1&1\end{pmatrix}$, $A = \begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$, $A^T = \begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$
> $$H = \begin{pmatrix}1&0&1&1&0\\0&1&1&0&1\end{pmatrix}$$

## Nøkkelobservasjon
Syndromet til en enkeltbitfeil i posisjon $i$ er **kolonne $i$ i $H$**. Derfor:
- Alle kolonner $\ne 0$ ⟹ alle 1-bits-feil **oppdages**.
- Alle kolonner **forskjellige** (og $\ne 0$) ⟹ alle 1-bits-feil kan **rettes**.

## Se også
[[Syndrome]] · [[Generator matrix]] · [[Oppskrift – Paritetsmatrise og syndrom]]
