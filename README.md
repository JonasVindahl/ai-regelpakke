# AI-regelpakke

Generelle regler til AI-assistenter og kodeagenter uden for mit eget system. Bygget ud fra en gennemgang af ca. 4.200 samtaler i Claude, ChatGPT, Codex og T3 (2023 til december 2026). Indeholder ingen hostnavne, nøgler, interne projekter eller persondata ud over det, der står i profilen.

## Filer

| Fil | Til | Hvordan |
|---|---|---|
| `01-kort-profil.md` | ChatGPT, Claude.ai, Gemini, Perplexity | Kopiér boks 1 og 2 ind i felterne til personlige instruktioner. Begge er under 1.500 tegn |
| `02-AGENTS.md` | Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode | Kopiér til den globale regelfil (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`) eller roden af et repo |
| `03-anti-ai-design.md` | Alt UI- og tekstarbejde | Brug som skill (læg den i `skills/anti-ai-design/SKILL.md`, eller zip den og upload under Claude.ai > Indstillinger > Skills), som projektfil eller vedhæft den i et Claude/ChatGPT-projekt. Indeholder designproces, farveregler, typografi og review-gate |
| `palette_make.py` | Nye farvepaletter | `python3 palette_make.py --hue 145 --rule split` eller `--random`. Bygger lys og mørk palet fra grundnuance og harmoniregel med kontrasttjek |
| `palette_check.py` | Tjek af paletter | `python3 palette_check.py --register palette-register.md "Navn: #bg #surf #text #accent"`. Advarer om AI-standardpaletter, retninger der ligner hinanden og genbrug fra tidligere projekter |
| `palette-register.md` | Dine godkendte paletter | Tilføj hver godkendt palet, så næste projekt ikke får samme look |
| `04-STATUS-skabelon.md` | Lange og delegerede opgaver | Kopiér til `STATUS.md` i projektet og bed AI'en holde den opdateret |
| `05-nye-erfaringer.md` | Baggrund | Nye generelle regler fra de seneste agent-samtaler |

## Hvorfor reglerne ser sådan ud

Gennemgangen fandt, at fejlene næsten altid opstår tre steder:

1. **For tidlig "færdig".** En smal test eller et grønt build bliver meldt som løst, selvom det rigtige brugerflow fejler. Kode eller råd, der ikke virker, og samme fejl gentaget efter en rettelse, var den største fejltype i både Claude og ChatGPT (ca. 45 procent).
2. **For tidligt stop.** AI'en stopper midt i godkendt arbejde eller beder om unødige bekræftelser.
3. **Tabt kontekst.** Krav, der kun lever i chatten, forsvinder ved lange samtaler, komprimering og skift mellem agenter. Samtalelængde alene giver ikke flere fejl. Det gør manglende krav på disk.

Derfor er der få, korte regler, og vægten ligger på verifikation, en statusfil og et review før noget vises.

## Gode råd

- Hold regelfilerne korte. Lange, gamle regler kan gøre nyere modeller dårligere. Kør jævnligt en oprydning (i Claude Code: `/doctor prompt-audit`).
- Mekanisk kontrol slår regeltekst. Hvor værktøjet har hooks eller tjek, så brug dem til de vigtigste regler.
- Fejl måles bedst med en blind stikprøve af egne samtaler en gang om måneden, ikke med nøgleord som "nej" og "stop", der kun fanger en lille del af rettelserne.
