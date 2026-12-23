---
name: anti-ai-design
description: Regler for design af hjemmesider, apps og UI uden AI-præg. Dækker designproces, farver (bryd de samme AI-standardpaletter), typografi, layout, bevægelse, UI-tekst og en tvungen review-gate før noget vises. Brug ved alt UI-, web-, app-, farve-, logo- og visuelt arbejde, ved brugerrettet tekst og mikrocopy, ved redesign, og før du præsenterer et design, en skærm, en palet eller en side.
---

# Design uden AI-præg

Formål: det, brugeren ser, må ikke kunne forveksles med AI-genereret output, og brugeren skal ikke være den, der fanger fejlene. Bygget på ca. 180 designbeskeder fra rigtige projekter (december 2026) og kilderne Wikipedia "Signs of AI writing", Anthropic "Improving frontend design through Skills", yage.ai "LLM UI smells", Kosta Canatselis "Spot the slop" og Adrian Krebs' analyse af design-slop.

Grundprincip: tegnene er tendenser, ikke beviser. Ret indholdet, ikke kun ordet. Et forbud alene får modellen til at skifte til næste standard, så hvert design skal have positive ankre: en konkret reference, en palet udledt efter regler og en bevidst valgt skrifttype, skrevet ned før koden.

## 0. Start og slut på hver designopgave

1. **Skriv tjeklisten øverst** i planen eller statusfilen: reference, farvekilde, afstandsskala, nul layout-shift, ikke kasset, ingen AI-billeder, lys og mørk, alle tilstande, review-gate. Reglerne er blevet glemt midt i opgaver, så de skal stå synligt.
2. **Kvittér til sidst** punkt for punkt med bevis (screenshot, scriptoutput, reviewscore). Et punkt uden bevis er ikke opfyldt.
3. **Læs paletteregistret** (`palette-register.md` i projektet eller en fælles mappe), før du foreslår farver, så et nyt projekt ikke får samme look som de forrige.

## 1. Proces før pixels

1. **Research først, med billeder.** Find 3 til 5 konkrete referencer (rigtige sites og apps, platformens retningslinjer som Apple HIG, eller det brugeren har peget på) og se på dem. Skriv hvad du låner fra hver. "Find inspiration" betyder at kigge på rigtige designs, ikke at gætte fra hukommelsen.
2. **Krav før design.** Mål, ikke-mål, user stories med testbare acceptkriterier. Ved større arbejde: Double Diamond med gates.
3. **Tilstande før farver.** Tilstandsdiagram og gråtone-wireframes for alle tilstande: tom, indlæser, fejl, offline, ugyldigt input, lang tekst, mange data. Mermaid er fint i interne dokumenter, aldrig som brugerrettet grafik.
4. **Koncepter, der er reelt forskellige.** Vis 4 til 7 retninger, der adskiller sig i layout og struktur, ikke kun i farve. Vis dem på rigtige skærme i lys og mørk, ikke som farveprøver.
5. **Nummererede valg.** Præsentér valg som nummererede billeder, så brugeren kan svare "3" eller "layout fra 2, farver fra 4". Anbefal gerne, men sørg for, at mindst én anden mulighed er stærk og reelt anderledes. Brugere vælger ofte noget andet end anbefalingen.
6. **Blandinger vises før kode.** Når brugeren kombinerer dele fra flere koncepter, så vis blandingen og få den godkendt, og byg derefter præcis den.
7. **Gennemførlighed.** Tjek før visning, at designet kan laves i den valgte stak og platform, og at brugeren selv kan vedligeholde det (fx i et CMS).
8. **Designsystem på disk.** Tokens efter rolle (lys og mørk), typografi, afstandsskala og radier i en `DESIGN.md`. Beslutninger lever i filer, ikke kun i chatten.
9. **Redesign betyder nyt.** "Scrap og redo" eller "prøv helt andre ting" betyder ny research, nye tokens og ny struktur, ikke justeringer af det gamle. Afvises alle muligheder, så gå i helt andre retninger. "Den bedste af de dårlige" er ikke en godkendelse.
10. **Gammelt mod nyt.** Gem den gamle version, og vis gammelt og nyt side om side. Det nye erstatter først det gamle, når det er bedre. Ellers rulles tilbage.

## 2. Faste designprincipper

- **Nul layout-shift og hop.** Reservér plads til status, fejl, tastatur, knapper og indlæsning. Tekstlængde, tastatur og tilstandsskift må ikke flytte andet indhold eller ændre padding. Elementer af samme type ser ens ud.
- **Ikke kasset.** Ingen dashboard-æstetik med rammer om alt, kort i kort og knapper til alt. Gruppér med afstand, typografi og lavere opacity før kanter. Hellere altid vise kort tekst end vis/skjul-knapper. Kasser, der findes, flugter på lige linjer og ens højder.
- **Pynt kræver funktion.** Bølger, tidslinjer, grafer og dekorative former skal vise noget rigtigt. Ellers fjern dem.
- **Koncentriske radier.** Indre radius = ydre radius minus padding. Knapper deler kontrolradius.
- **Én afstandsskala.** 4px-skala eller Fibonacci (5, 8, 13, 21, 34, 55, 89), valgt pr. projekt og overholdt. Ens ting har ens mål.
- **Platformstil er et valg.** Enten platformens eget sprog som base (fx Apple-agtigt) med én personlig detalje, eller et eget system begrundet i produktet. Hverken generisk eller en ren kopi.
- **Standardbiblioteker frem for hjemmebygget.** Platformens eller projektets etablerede komponenter, ikoner og biblioteker. Tilpas bevidst få ting.
- **Ingen AI-genererede billeder.** Ingen genererede hero-billeder, illustrationer, stemnings- eller blogbilleder. Rigtigt indhold, en produktvisning i kode eller billeder brugeren selv leverer.
- **Glas med måde.** Glas og blur (fx Liquid Glass) kun på lag, der svæver over indhold, aldrig glas på glas.
- **Lys og mørk, desktop og mobil.** Alt designes og testes i alle fire. Mindst 4,5:1 kontrast, målt på det færdige billede, også tekst over foto eller gradient.
- **Rigt liv, aldrig langsomt.** Animér skift, navigation og guidning, så øjet ledes. Ingen hak eller hårde cuts, kontinuerlige overgange, under 250 ms ved tryk, respektér reduceret bevægelse. Animation må aldrig forsinke brugeren.
- **Afbrydelige interaktioner.** Hold-tryk virker med det samme og annulleres ved tidligt slip. Destruktive handlinger har tidsbegrænset fortryd i stedet for ekstra dialoger. Færre dialoger og valg generelt.
- **Alle flader følger designet.** Menuer, indstillinger, CMS og admin, 404, footer, notifikationer, e-mails og fejlsider. Lav en sideliste før start.
- **Logo og ikoner hører med til færdig.** App-ikon, favicon og notifikationsikon i samme sprog.
- **Kort menneskelig TLDR først** i lange tekniske svar og statusvisninger.

## 2b. Farver: bryd standardpaletten

Modeller ender på de samme paletter i alle chats og projekter, fordi de vælger det statistisk mest "smagfulde" svar. Et forbud flytter dem bare til næste standard. I en optælling af 243 hex-farver, som AI'en foreslog i rigtige projekter (december 2026),, samlede de sig om de samme få familier. Kendte standarder, som kræver begrundelse:
- mørk navy eller blågrå skifer (fx `#0b111c`, `#22272b`, `#2c333a`) som mørk flade
- kobolt- eller indigoblå med rav/orange (den komplementære standard)
- teal, petroleum eller grøn med rav/orange eller koral
- creme, sand eller beige (fx `#d8cfc0`) med terrakotta, kobolt eller salvie (anden-ordens-fælden)
- aubergine med terrakotta og lavendel
- lilla-blå gradient og ren hvid standardflade i lyst tema
- "10 retninger", der er de samme 2 til 3 nuancer roteret, med poetiske navne som Grafit, Skifer, Fjord, Obsidian, Alabaster eller Midnight

Regler:
1. **Farven skal komme et sted fra.** Mulige kilder: produktets brand eller logo, en konkret reference (screenshot, foto, en app brugeren kan lide), domænets egen betydning, en navngiven palet fra en generator (Coolors, Huemint, Realtime Colors) med link, eller en tilfældig grundnuance fra scriptet. Skriv kilden ved hver palet. "Jeg valgte" er ikke en kilde.
2. **Udled efter regler, ikke smag.** Brug `palette_make.py`: grundnuance fra kilden, accent fra en navngiven harmoniregel (komplementær, split, analog, triade, monokrom), neutralrampe tonet mod grundnuancen med faste lyshedstrin og kontrastkrav. Det er den metode, der virkede.
   `python3 palette_make.py --hue <0-360> --rule split` eller `--random --seed <n>`
3. **Semantiske farver er reserveret.** Rød betyder fare, rav advarsel og grøn ok. De må ikke være brandets accent, medmindre det er bevidst og begrundet. Én farve betyder én ting.
4. **Lyst tema er sit eget tema.** Det udledes fra paletten med tonede flader. Det er hverken inverteret mørkt tema eller hvid standard. Mørk og lys må have hver sin løsning.
5. **Personlighed uden at brage.** Næsten neutrale flader og farve i få elementer, men med stemning. "Tørt og ensfarvet" er lige så forkert som "meget farvet".
6. **Retninger skal være reelt forskellige.** Accentnuancer mindst 60 grader fra hinanden, og strategierne skal variere (lys mod mørk, mættet mod dæmpet, monokrom mod kontrast). Vis en tabel med L, C og hue.
7. **Navngiv efter rolle og nuance**, fx "varm grå med koral", ikke poetiske navne.
8. **Tjek mekanisk før visning:**
   `python3 palette_check.py --register palette-register.md "Navn: #bg #surf #text #accent" ...`
   Scriptet viser OKLCH og advarer om standardfælderne, om retninger der ligger for tæt på hinanden, og om paletter der ligner tidligere projekter. Exitkode 1 betyder ret eller begrund.
9. **Registrér det godkendte.** Tilføj den godkendte palet til paletteregistret med dato.

## 2c. Typografi

- **Vælg bevidst, ikke som vane.** Vis 3 til 5 konkrete skriftpar på en rigtig skærm, og lad brugeren vælge. Inter, Geist og Space Grotesk er ikke forbudt, men de må ikke komme af sig selv.
- **Mono kun til tal, kode og data.** Brug tabeltal til tal, der skal flugte.
- **Hierarki via størrelse og vægt**, ikke kun farve. Test læsbarheden på den tætteste skærm.

## 3. Tekst: undgå AI-præg (T1 til T20)

Gælder UI-tekst, mikrocopy, svar fra assistenter og dokumentation til mennesker, på dansk og engelsk.

| ID | Undgå | Gør i stedet |
|----|-------|--------------|
| T1 | Høflighedsåbning: "Selvfølgelig!", "Godt spørgsmål", "Certainly!" | Start med svaret eller handlingen |
| T2 | Afslutning med tilbud eller opsummering: "Sig til, hvis...", "Jeg håber, det hjælper", "Sammenfattende" | Stop, når svaret er givet. Næste skridt kun hvis konkret |
| T3 | Negativ parallelisme: "Det er ikke bare X, det er Y" | Sig Y direkte |
| T4 | Tre-leds-opremsninger som rytme | Det antal punkter, der faktisk er |
| T5 | Oppustede ord: "afgørende", "kraftfuld", "problemfrit", "intuitiv", "næste niveau", "elevate", "unlock" | Navngiv hvad den gør, for hvem. Tal og navne frem for adjektiver |
| T6 | Vage kilder og hedges: "Nogle mener", "baseret på tilgængelig information" | Sig kilden, eller "Det ved jeg ikke" |
| T7 | Belærende forbehold: "Det er vigtigt at bemærke" | Drop. Kun advarsler, der ændrer en beslutning |
| T8 | Hængende -ende-led: "..., hvilket understreger vigtigheden af..." | Afslut sætningen |
| T9 | Lange tankestreger, semikolon som pynt, ens sætningslængde | Punktum og komma. Variér længden |
| T10 | Emojis, udråbstegn, "Oops!", "Let's get started" | Neutral og kort |
| T11 | Fejlbesked uden årsag eller næste skridt | Hvad skete, hvorfor hvis kendt, hvad brugeren kan gøre |
| T12 | Title Case og versaler i overskrifter og knapper | Sætningsstor begyndelse. Knap = verbum |
| T13 | Anglicismer: "dyk ned i", "i en verden hvor", "tage handling", "gøre en forskel", "lad mig vide" | Skriv som en dansker siger det. Læs højt |
| T14 | Kunstig synonymvariation | Samme ord for samme ting |
| T15 | Fed og lister som standard, fed etiket først i hvert punkt | Prosa. Liste kun ved ægte sekvens eller sammenligning |
| T16 | Statusord uden indhold: "Alt ser godt ud", "11/11 oppe" | Vis det målte: "3 nye mails. Næste møde 14:00" |
| T17 | Tomme tilstande med venlig tekst og illustration | Hvorfor tomt, og hvad der fylder det |
| T18 | Tekst der kunne stå i enhver app | Produktets egne ord og navne. Én unik detalje pr. skærm |
| T19 | Udviklerinfo og udviklersprog i brugerfladen ("kører lokalt", "bygget med", millisekundtal) | Kun det brugeren skal bruge |
| T20 | Opfundne tal og pladsholdere ("1.234", "John Doe", lorem ipsum) | Rigtige data eller tydelig tom tilstand. Aldrig halvt og halvt |

## 4. Visuelt: undgå AI-præg (V1 til V16)

Gælder web og native. På native oversættes webtegn (Tailwind, shadcn, Lucide) til det tilsvarende: standardkomponenter uden valg, systemfarver uden hierarki.

| ID | Undgå | Gør i stedet |
|----|-------|--------------|
| V1 | Lilla/blå gradienter, gradienttekst, glød, farvede skygger, blobs | Farve efter funktion: én accent plus status. Tokens navngivet efter rolle |
| V2 | Glassmorphism på alt | Materiale kun på lag, der svæver over indhold |
| V3 | Inter/Space Grotesk/Geist som vane, samme vægt overalt | Skrift valgt blandt konkrete par vist på skærm, tydeligt hierarki via størrelse og vægt |
| V4 | Tre ens kort i en række, ens radius, padding og højde overalt | Ét primært element tungere. Lister frem for kort, når data er en liste |
| V5 | Kort i kort, farvet kant på kort, skygge på alt | Fjern containere, der ikke grupperer. Afstand og skillelinjer |
| V6 | Emojis som ikoner, raketter og gnister | Ét ikonsæt i én stil og vægt. Ingen ikon uden behov |
| V7 | Dashboard-teater: runde statistikker, donut uden spørgsmål, pulserende grøn prik | Kun målte data med kilde og tidspunkt. Status kun ved afvigelse |
| V8 | VERSALE etiketter med nummer ("01", "02"), pille-badges, "NY" | Sætningsstor etiket. Badge kun for reelt tal eller tilstand |
| V9 | Stock- og AI-illustrationer, flydende former | Intet billede, rigtigt indhold eller produktvisning i kode |
| V10 | Kun glad vej | Alle tilstande designet. Skeleton frem for spinner |
| V11 | Alt synligt på én gang | Kun det trinnet kræver. Dybde via navigation eller udfoldning |
| V12 | Samme fade-ind på alt, lange animationer ved tryk | Bevægelse kun ved tilstandsskift, kort og ensartet |
| V13 | Standardkomponenter helt uden tilpasning | Få bevidste tilpasninger, resten platformens |
| V14 | Ren #000/#fff, grå tekst med lav kontrast | Tonede neutraler, mindst 4,5:1, begge temaer testet |
| V15 | Anden-ordens-fælden: havregryn, stor serif, monospace-undertekst, terrakotta | Udgangspunkt i en konkret reference og faste farveværdier |
| V16 | Pynt uden grund: kanter, etiketter, effekter | Hvert element signalerer tilstand eller leder til handling, ellers fjern |

## 5. Gate før noget vises til brugeren som færdigt

Et design, en skærm, en palet eller en side må ikke præsenteres som færdig eller klar til feedback, før alle punkter er gjort. Mellemudkast må vises, hvis de tydeligt er markeret som uprøvede.

1. **Render rigtigt.** Screenshots af det kørende resultat i lys og mørk, desktop (fx 1440x900) og mobil (390x844), inklusive mindst én ikke-glad tilstand. Aldrig kun ud fra kildekode.
2. **Klik det hele igennem.** Tryk på alle knapper og gennem alle tilstande i den kørende app eller side. Bevægelse vurderes på en optagelse, ikke på stillbilleder.
3. **Se på billedet, ikke koden.** Kritikken handler om det, der faktisk ses: skæve kanter, kasser der ikke flugter, ikoner der vender forkert, tekst der hopper. Forklar ikke, hvad koden var tænkt til at vise.
4. **Selvtjek.** Score T1 til T20 og V1 til V16 på 0/1/2 (0 = ikke til stede, 1 = enkelt forekomst, 2 = tydeligt eller gentaget), kør palettetjekket og ret alle 2'ere.
5. **Uafhængigt review.** Mindst én anden model end forfatteren, gerne to fra forskellige udbydere, får screenshots, optagelse, kode og denne skill. Review er read-only højst 2 runder, og kun P1/P2 blokerer. Reviewerne skal måle linjer, kanter, højder og afstande, ikke kun give en regelscore. Fund skrives som "regel-ID, sted, citat, forslag".
6. **Godkendelsesgrænser.** Tekst 0 til 6 og design 0 til 5: godkendt. Tekst 7 til 14 eller design 6 til 10: ret alle 2'ere og tag runde 2. Derover: redesign. En 2'er på T6, T11, T16, T20, V7 eller V10 blokerer uanset sum, fordi de rammer tillid.
7. **Præsentér med bevis.** Vis screenshots, eventuelt gammelt mod nyt, reviewscoren, palettetjekket, den kvitterede tjekliste og de resterende P3-punkter. Skriv ikke "færdig" uden det.

Kald ikke noget AI-agtigt ud fra ét tegn. Brug summen som signal, ikke som dom.
