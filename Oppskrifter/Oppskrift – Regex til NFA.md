---
tags: [oppskrift, tema/04]
---
# Oppskrift – Regex → NFA

**Brukes på:** øving 4. Se [[Thompson's construction]].

## Steg
1. **Parse regex-en** i biter: finn ytterste `|`, deretter konkatenering, deretter `*`/`+`/`?`.
2. **Bygg nedenfra:** enkeltbokstaver først, så kombiner.
3. **Lim med ε:**
   - $r|s$: ny start med ε til begge, begge slutter med ε til ny slutt.
   - $rs$: slutt av $r$ → start av $s$.
   - $r^*$: ε-pil tilbake (repeter) + ε-pil forbi (hopp over).
   - $r^+ = rr^*$: bare pil tilbake, ingen hopp over.
4. **Flere token-klasser:** én felles start med ε til hver del-NFA. Merk slutt-tilstandene med klassenavn.
5. Du kan forenkle ε-kjeder når det er tydelig at språket ikke endres.

> [!example] Øving 4: kw = `42|422`, sp = `4*2`, nu = `[1234]+`
> ```mermaid
> stateDiagram-v2
>   direction LR
>   [*] --> S
>   S --> k0: ε
>   S --> p0: ε
>   S --> n0: ε
>   k0 --> k1: 4
>   k1 --> k2: 2
>   k2 --> k3: 2
>   p0 --> p0: 4
>   p0 --> p1: 2
>   n0 --> n1: 1,2,3,4
>   n1 --> n1: 1,2,3,4
>   k2 --> [*]: kw
>   k3 --> [*]: kw
>   p1 --> [*]: sp
>   n1 --> [*]: nu
> ```
