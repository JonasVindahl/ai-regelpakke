---
name: anti-ai-design
description: Regler mod AI-præg i tekst og design, faste designprincipper og en tvungen review-gate før UI vises. Brug ved alt UI-, web-, app- og visuelt arbejde, ved brugerrettet tekst og mikrocopy, og før du præsenterer et design, en skærm eller en side som færdig.
---

# Anti-AI-design og review-gate

Formål: det, brugeren ser, må ikke kunne forveksles med AI-genereret output, og brugeren skal ikke være den, der fanger fejlene. Hovedkilder: Wikipedia "Signs of AI writing", Anthropic "Improving frontend design through Skills", yage.ai "LLM UI smells", Kosta Canatselis "Spot the slop" og Adrian Krebs' analyse af design-slop.

Grundprincip: tegnene er tendenser, ikke beviser. Ret indholdet, ikke kun ordet. Et forbud alene får modellen til at skifte til næste standard, så hvert design skal have positive ankre: en konkret reference, faste farveværdier og en valgt skrifttype, skrevet ned før koden.

## 1. Proces før pixels

1. **Research først.** Find 2 til 3 konkrete platformreferencer, før du designer komplekse skærme (Apple HIG, Raycast, Spotlight, Linear, systemapps eller det brugeren har peget på). Skriv hvad du låner fra hver.
2. **Krav før design.** Mål, ikke-mål, user stories med testbare acceptkriterier. Ved større arbejde: Double Diamond med gates (Discover, Define, Develop, Deliver).
3. **Tilstande før farver.** Tilstandsdiagram (Mermaid) og gråtone-wireframes for alle tilstande: tom, indlæser, fejl, offline, ugyldigt input, lang tekst, mange data. Først derefter visuelt design.
4. **Designsystem på disk.** Tokens efter rolle (OKLCH-palet, lys og mørk), typografi, afstandsskala og radier i en `DESIGN.md` eller tilsvarende. Krav og beslutninger lever i filer, ikke kun i chatten.

## 2. Faste designprincipper

- **Nul layout-shift og hop.** Reservér plads til status, fejl, tastatur, knapper og indlæsning. Tilstandsskift må ikke flytte andet indhold.
- **Ikke kasset.** Ingen dashboard-æstetik med rammer om alt, kort i kort og knapper til alt. Gruppér med afstand, typografi og lavere opacity før kanter og ekstra vis/skjul-knapper.
- **Koncentriske radier.** Indre radius = ydre radius minus padding. Knapper deler kontrolradius.
- **Én afstandsskala.** 4px-skala eller Fibonacci (5, 8, 13, 21, 34, 55, 89), valgt pr. projekt og overholdt. Ens ting har ens mål.
- **Standardbiblioteker frem for hjemmebygget.** Brug platformens eller projektets etablerede komponenter, ikoner og biblioteker. Tilpas bevidst få ting (farve, afstand, skrift).
- **Ingen AI-genererede pyntebilleder.** Ingen genererede hero-billeder, illustrationer eller stemningsbilleder. Brug rigtigt indhold, en produktvisning bygget i kode eller billeder brugeren selv leverer.
- **Glas med måde.** Glas- og blureffekter (fx Liquid Glass) kun på lag, der svæver over indhold, aldrig glas på glas.
- **Lys og mørk, desktop og mobil.** Alt designes og testes i alle fire. Mindst 4,5:1 kontrast.
- **Liv med grund.** Mikrointeraktioner kun ved tilstandsskift eller for at lede til en handling. Systemfjedre eller én easing-kurve, under 250 ms ved tryk, respektér reduceret bevægelse.
- **Kort menneskelig TLDR først** i lange tekniske svar og statusvisninger.

## 2b. Farver: bryd standardpaletten

Modeller ender på de samme paletter i alle chats og projekter, fordi de vælger det statistisk mest "smagfulde" svar. Et forbud flytter dem bare til næste standard. Kendte standarder:
- mørk blågrå skifer (fx `#22272b`, `#2c333a`) med teal, petroleum eller grøn accent og rav/orange som andenfarve
- beige/havregryn med terrakotta og salvie (anden-ordens-fælden)
- lilla-blå gradient
- "10 retninger", der er de samme 2 til 3 nuancer roteret, med nordiske materialenavne som Grafit, Skifer, Fjord, Salt og Granskov

Regler:
1. **Farven skal komme et sted fra.** Mulige kilder: produktets brand eller logo, en konkret reference (screenshot, foto, en app brugeren kan lide), domænets egen betydning, eller en navngiven palet fra en generator (Coolors, Huemint, Realtime Colors) med link. Skriv kilden ved hver palet. "Jeg valgte" er ikke en kilde.
2. **Udled i OKLCH fra en bevidst valgt grundnuance.** Byg neutralrampen tonet mod grundnuancen og ikke mod standard-blågrå. Vælg accent med en navngiven harmoniregel (komplementær, split-komplementær, analog, triade, monokrom), og skriv hue-vinklerne.
3. **Retninger skal være reelt forskellige.** Accentnuancerne skal ligge mindst 60 grader fra hinanden, og strategierne skal variere (lys mod mørk, mættet mod dæmpet, monokrom mod kontrast). Vis en tabel med L, C og hue.
4. **Navngiv efter rolle og nuance**, fx "varm grå med koral", ikke poetiske navne, der skjuler at retningerne ligner hinanden.
5. **Standardfælden kræver begrundelse.** Ender en palet alligevel i en af standarderne ovenfor, så skriv hvorfor netop den passer til produktet. Ellers vælg om.
6. **Tjek mekanisk:** `python3 palette_check.py "Navn: #hex #hex ..." "Navn 2: ..."`. Scriptet viser OKLCH og advarer om standardfælderne og om retninger, der ligger for tæt på hinanden. Exitkode 1 betyder ret eller begrund.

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
| T16 | Statusord uden indhold: "Alt ser godt ud" | Vis det målte: "3 nye mails. Næste møde 14:00" |
| T17 | Tomme tilstande med venlig tekst og illustration | Hvorfor tomt, og hvad der fylder det |
| T18 | Tekst der kunne stå i enhver app | Produktets egne ord og navne. Én unik detalje pr. skærm |
| T19 | Udviklerinfo i brugerfladen ("kører lokalt", "bygget med") | Kun det brugeren skal bruge |
| T20 | Opfundne tal og pladsholdere ("1.234", "John Doe", lorem ipsum) | Rigtige data eller tydelig tom tilstand. Aldrig halvt og halvt |

## 4. Visuelt: undgå AI-præg (V1 til V16)

Gælder web og native. På native oversættes webtegn (Tailwind, shadcn, Lucide) til det tilsvarende: standardkomponenter uden valg, systemfarver uden hierarki.

| ID | Undgå | Gør i stedet |
|----|-------|--------------|
| V1 | Lilla/blå gradienter, gradienttekst, glød, farvede skygger, blobs | Farve efter funktion: én accent plus status. Tokens navngivet efter rolle |
| V2 | Glassmorphism på alt | Materiale kun på lag, der svæver over indhold |
| V3 | Inter/Space Grotesk/Geist som vane, samme vægt overalt | Bevidst valgt skrift, tydeligt hierarki via størrelse og vægt |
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

## 5. Gate før noget vises til brugeren

Et design, en skærm eller en side må ikke præsenteres som færdig eller klar til feedback, før alle punkter er gjort. Mellemudkast må vises, hvis de tydeligt markeres som uprøvede.

1. **Render rigtigt.** Screenshots af det kørende resultat i lys og mørk, desktop (fx 1440x900) og mobil (390x844), inklusive mindst én ikke-glad tilstand. Aldrig kun ud fra kildekode.
2. **Selvtjek.** Score T1 til T20 og V1 til V16 på 0/1/2 (0 = ikke til stede, 1 = enkelt forekomst, 2 = tydeligt eller gentaget) og ret 2'erne.
3. **Uafhængigt review.** En anden model end forfatteren får screenshots, kode og denne tjekliste og scorer read-only (højst 2 runder, kun P1/P2 blokerer). Fund skrives som "regel-ID, sted, citat, forslag".
4. **Godkendelsesgrænser.** Tekst 0 til 6 og design 0 til 5: godkendt. Tekst 7 til 14 eller design 6 til 10: ret alle 2'ere og tag runde 2. Derover: redesign. En 2'er på T6, T11, T16, T20, V7 eller V10 blokerer uanset sum, fordi de rammer tillid.
5. **Præsentér med bevis.** Vis screenshots, scoren fra reviewet og de resterende P3-punkter. Skriv ikke "færdig" uden det.

Kald ikke noget AI-agtigt ud fra ét tegn. Brug summen som signal, ikke som dom.
