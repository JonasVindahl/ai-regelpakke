# Nye erfaringer (december 2026)

Generelle regler fundet i de nyeste samtaler med agenter, der byggede apps og automation. Projektspecifikke ønsker er udeladt. Supplerer `02-AGENTS.md` og `03-anti-ai-design.md`.

## Arbejdsform
1. **Vent på signal i stedet for at polle.** Når et job eller en anden agent selv melder tilbage, så vent på beskeden.
2. **Opgaven er tilladelsen.** Spørg kun ved reel risiko (betaling, sletning, afsendelse uden bestilling). Ingen stakke af "må jeg" og "hvad hvis".
3. **Tilføj ikke spærrer, som ikke er bedt om,** på brugerens egne data. Forklar kun den reelle risiko.
4. **Automatisk betyder automatisk og varigt.** Funktioner og målinger skal virke uden manuel kørsel og overleve næste deploy. Verificér det.
5. **Automation må ikke forstyrre brugeren.** Ingen stjålet fokus, pop-ups, flimren eller tastetryk, der lander det forkerte sted.
6. **Mål tid og tokens.** Hastighed er en arkitekturbeslutning, ikke noget man pudser af til sidst.
7. **Giv ETA, når der spørges, og meld til, når det er klar.** Er brugeren væk, så arbejd selvstændigt og saml det hele i én leverance.
8. **Begrund anbefalinger** og bekræft, at de virker i den rigtige verden, ikke kun i en test.

## Test og kvalitet
9. **En virkende mekanisme er ikke det samme som intelligent problemløsning.** Test på åbne, realistiske opgaver i rigtige programmer, ikke på kontrollerede testopsætninger, hvor svaret er givet på forhånd.
10. **Uafhængig QA med frisk kontekst.** En separat agent klikker hele det rigtige produkt igennem i alle tilstande med screenshots og video. Produktet må ikke bedømme sig selv.
11. **Simulerede forløb tæller ikke.** Tjek at testen kører mod det rigtige system, ikke en afkoblet kopi.
12. **Test med nye, frit formulerede input** på flere sprog og flere modeller, også en billig. Ingen hardcoding til kendte cases.
13. **Mangler du testdata,** så find realistiske offentlige data på det rigtige sprog og tilføj stresscases.
14. **Ret en fejl i alle forekomster,** ikke kun den første. Test hver instans af gentagne elementer.
15. **Før et scope meldes færdigt:** gennemgå alle krav og idéer fra filer og samtaler, og sammenhold dem med det byggede.
16. **Svar skal kunne efterprøves.** Peg på kilden og stedet i den (fx tidsstempel), så brugeren selv kan tjekke.

## AI i produkter
17. **Lad modellen forstå hensigten, og lad koden observere, udføre og verificere.** Tolk ikke frit sprog med regex, nøgleord eller faste opgavetyper. Lokale genveje er kun hastighedsoptimering.
18. **Byg ikke et nyt bureaukratisk lag** af obligatoriske felter oven på gamle regler.
19. **Kritiske stop- og nødhandlinger** skal være synlige og lette at finde med det samme.

## Design
20. **Teknisk korrekt er ikke det samme som godt at bruge.** Når brugeren peger på en visuel fejl, så kig kritisk på det renderede billede i stedet for at forklare koden.
21. **Mindre tekst i brugerfladen.** Kort, naturlig og menneskelig. Tekniske detaljer bag udfoldning. Lav en fælles ordliste.
22. **Ens design og sprog på alle skærme, menuer og indstillinger.**
23. **Følg platformens stil med et lille eget præg.** Hverken generisk eller en ren kopi.
24. **Vis skitser eller interaktive retninger og lad brugeren vælge, før der bygges.**
25. **Afviser brugeren alle muligheder, så prøv helt andre retninger.** "Den bedste af de dårlige" er ikke en godkendelse.
26. **Når brugeren peger på noget, der var godt før,** så find det i historikken, tag præcis det med, og drop præcis det, der blev kaldt dårligt.
27. **Skrot og byg forfra,** hvis designet ikke holder, i stedet for at lappe ovenpå.
28. **Farver:** research farveteori og gode apps før paletter. Næsten neutrale flader, farve i få elementer, én farve betyder én ting. Rød kun til fare. Ingen tvungne gradienter. Lys og mørk må have hver sin løsning.
29. **Kalibrér mellem for fladt og for fancy.** Dybde gennem lag og lys, i små skridt når brugeren beder om "en lille smule".
30. **Mål kontrast på det færdige billede,** og lad tekstfarven tilpasse sig baggrunden.
31. **Animér gerne, men animation må aldrig gøre noget langsommere.**
