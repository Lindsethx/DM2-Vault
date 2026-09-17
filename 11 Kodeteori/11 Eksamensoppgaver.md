---
tags: [eksamen, tema/11]
---
# 11 · Eksamensoppgaver – Kodeteori

[[11 Kodeteori|← Teori]] · [[11 Øvingsoppgaver|Øvingsoppgaver]] · [[11 Cheatsheet|Cheatsheet]]

> [!info] Oppgave 11 bruker nesten alltid generatormatriser
> Se også [[12 Eksamensoppgaver]] – der ligger 2022–2025.

## 2021 – Oppgave 21: to koder
$E_1(w_1w_2w_3) = w_1w_2w_3w_1w_2$ og $E_2(w_1w_2w_3) = w_1w_2w_3w_4w_5$ med $w_4 = w_1 + w_2$, $w_5 = w_2 + w_3$. Maksimal vekt av feil som oppdages?

**Metode:** [[Oppskrift – Kodeord og d_min]]

> [!tip]- Hint
> Begge er gruppekoder. Se etter kodeord med vekt 1. Hva skjer med $w_3$ i $E_1$?

> [!success]- Løsning
> $E_1$: kodeord $\{00000, 00100, 01001, 01101, 10010, 10110, 11011, 11111\}$. $00100$ har vekt 1 → $d_{min} = 1$ → oppdager **ikke engang alle 1-bits-feil** (en feil i bit 3 går uoppdaget).
> $E_2$: $\{00000, 00101, 01011, 01110, 10010, 10111, 11001, 11100\}$. Min vekt 2 → oppdager feil av vekt ≤ 1.
