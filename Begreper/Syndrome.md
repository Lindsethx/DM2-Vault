---
aliases: [syndrom, syndromet, S = H r^T, syndrome decoding]
tags: [begrep, tema/12]
---
# Syndrome $S = H\,r^T$

> [!abstract] Kort sagt
> Et «fingeravtrykk» av feilen. $S = 0$ ⟺ $r$ er et kodeord. Hvis $r = c + e$: $S = H r^T = H e^T$ – syndromet avhenger **bare av feilen**, ikke av hvilket kodeord som ble sendt.

## Regne ut
$H r^T$ = summen (mod 2) av de **kolonnene i $H$** der $r$ har 1.

> [!example] Eksamen 2025: $r = 11110$
> $H = \begin{pmatrix}1&0&1&1&0\\0&1&1&0&1\end{pmatrix}$. $r$ har 1 i posisjon 1–4.
> Kolonne 1+2+3+4 $= (1,0)^T + (0,1)^T + (1,1)^T + (1,0)^T = (3,2)^T \equiv (1,0)^T$.
> $S = (1,0)^T\ne 0$ → ikke et kodeord.

> [!example] Eksamen 2022: $r = 100010$
> $H = \begin{pmatrix}1&1&0&1&0&0\\1&0&1&0&1&0\\1&1&1&0&0&1\end{pmatrix}$. Kolonne 1 + kolonne 5 $= (1,1,1)^T + (0,1,0)^T = (1,0,1)^T$.

> [!casio] Casio
> Mat A = $H$, Mat B = $r$ som **kolonne** ($n\times1$). `Mat A × Mat B`, les partall→0, oddetall→1.

## Se også
[[Parity check matrix]] · [[Coset leader decoding]]
