---
aliases: [kodingsfunksjon, koding, encoding, blokkode, block code, E(w), repetisjonskode, repetition code, triple repetition]
tags: [begrep, tema/11]
---
# Encoding function $E$

> [!abstract] Kort sagt
> $E: (\mathbb{Z}/2)^k\to(\mathbb{Z}/2)^n$ legger til $n - k$ ekstra bits (redundans) til en melding på $k$ bits. Bildene $E(w)$ er [[Codeword|kodeordene]].

## Klassiske eksempler

| Kode | $E(w)$ | $d_{min}$ | Kan |
|---|---|---|---|
| Dobling (øving 11a) | $w_1w_1$ | 2 | oppdage 1 |
| [[Parity bit\|Paritet]] (11b) | $w_1w_2(w_1{+}w_2)$ | 2 | oppdage 1 |
| Repetér blokk (11c) | $w_1w_2w_3\,w_1w_2w_3$ | 2 | oppdage 1 |
| Tredobling | $www$ (1 bit) | 3 | oppdage 2 / rette 1 |

> [!example] Øving 11.1a – list kodeord
> $E_1(w_1) = w_1w_1$: kodeord $\{00, 11\}$, $d_{min} = 2$.

## Se også
[[Generator matrix]] · [[Minimum distance]]
