---
tags: [oppskrift, tema/05]
---
# Oppskrift – Norsk setning → LTL

Se [[Linear temporal logic]].

## Steg
1. **Finn atomene** (proposisjoner): `reboot`, `req`, `grant`, …
2. **Oversett tidsordene:**

   | Ord | Operator |
   |---|---|
   | alltid, aldri (= alltid ikke) | $G$ |
   | til slutt, en gang, kommer til å | $F$ |
   | i neste steg, umiddelbart etter | $X$ |
   | helt til, inntil | $U$ |
   | «hver gang A, så (til slutt) B» | $G(A\Rightarrow F\,B)$ |
   | uendelig ofte / alltid igjen | $G\,F$ |
   | fra et punkt av, for alltid | $F\,G$ |

3. **Bygg innenfra og ut.**
4. **Les formelen høyt tilbake** på norsk og sjekk at den betyr det samme.

> [!example] Øving 5: «We can always reboot»
> $G\,F\,\text{reboot}$ – uansett hvor langt vi har kommet, kommer det en reboot senere.
> (Å *kunne* noe er egentlig en mulighet – det uttrykkes presist i grenetids-logikk som CTL: $AG\,EF\,\text{reboot}$. I LTL er $GF$ det vanlige svaret.)
