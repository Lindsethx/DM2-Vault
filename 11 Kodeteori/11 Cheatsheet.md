---
tags: [cheatsheet, tema/11]
---
# 11 · Cheatsheet – Kodeteori

## Grunnbegreper
- $E: (\mathbb Z/2)^k\to(\mathbb Z/2)^n$ · kodeord $= E(w)$ · $|C| = 2^k$
- Mottatt $r = c + e$ (XOR) · vekt av feil = $wt(e)$
- $wt(w)$ = antall 1 · $d(v,w)$ = antall ulike posisjoner = $wt(v + w)$

## $d_{min}$

| | krav |
|---|---|
| oppdage alle feil av vekt $\le k$ | $d_{min}\ge k + 1$ |
| rette alle feil av vekt $\le k$ | $d_{min}\ge 2k + 1$ |

- Gruppekode: $d_{min}$ = minste vekt ≠ 0
- «Kan ikke oppdage vekt $d$»: send $0\cdots0$, feil = kodeord av vekt $d$

## Sannsynlighet ($n$ bits, bitfeil $p$)

| | |
|---|---|
| 0 feil | $(1-p)^n$ |
| nøyaktig $e$ | $\binom ne p^e(1-p)^{n-e}$ |
| høyst 1 | $(1-p)^n + np(1-p)^{n-1}$ |

$n$ = lengden på **kodeordet**

## Klassiske koder

| Kode | $n$ | $d_{min}$ |
|---|---|---|
| dobling $ww$ | $2k$ | 2 |
| én paritetsbit | $k+1$ | 2 |
| tredobling (1 bit) | 3 | 3 |
