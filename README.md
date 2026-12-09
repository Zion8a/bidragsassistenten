# Bidragsassistenten – QA-arbetsprov för en lokal AI-assistent

**In English:** A QA portfolio project that tests a small local AI assistant (Ollama, qwen3.5:4b) answering questions about a *fictional* grant scheme for associations. 12 test cases × 3 rounds (manual, API-driven with Claude Code, and UI automation with Python + Playwright in Edge) = 36 runs against app version 0.2. Result: 21 passed, 15 failed, with four findings that reproduced in all three rounds. The assistant sometimes gives a confident but wrong or self-contradictory answer about a membership rule or about late submissions. Two findings are rated High severity because an association could skip an application it is entitled to make. All rules, cases and associations are invented. Decision report (Swedish): [rapporter/RAPPORT-app0.2-utkast.md](rapporter/RAPPORT-app0.2-utkast.md).

---

**Innehåll:** [Syfte](#varför-projektet-finns) · [Appen](#vad-appen-är-och-hur-den-fungerar) · [Vad som testats](#vad-som-har-testats) · [Resultat](#resultat-app-02-regelunderlag-01-qwen354b-temperatur-02) · [Annan modell](#kan-en-annan-modell-göra-svaren-säkrare) · [Skarpt läge](#hur-skulle-den-fungera-i-ett-skarpt-läge) · [Begränsningar](#begränsningar) · [Hitta rätt](#hitta-rätt)

## Varför projektet finns
Projektet är ett arbetsprov i mjukvarutestning som visar hur man kan testa en AI-assistent på ett sätt som en produktägare kan fatta beslut utifrån: från fråga till ordagrant svar, vidare till källregel och möjlig konsekvens. Det visar också hur manuell testning, AI-stödd testning och automatiserad UI-testning (Python och Playwright) kan kombineras och redovisas separat. Bakgrunden är idén att en fristående kvalitetstestning av svenska kunskapsassistenter kan vara en framtida tjänst. Det är en idé och inte prövat: ingen betalningsvilja är verifierad.

Ämnet, föreningsbidrag, är valt för att det är ett område där ett felaktigt svar får en konkret följd: en förening kan avstå från att söka eller söka i onödan.

**Projektägare och testare:** Johan Larsson. Testobjektet och testskripten är byggda med AI-stöd (ChatGPT och Claude Code). Testdesign, körning, bedömning och analys är gjorda och granskade av projektägaren.

## Vad appen är och hur den fungerar
En liten lokal webbapp i Python (`app/assistent.py`, bara standardbiblioteket) som körs på datorn och pratar med en lokal modell via [Ollama](https://ollama.com). Inga uppgifter lämnar datorn.

- **Regelkälla:** `app/Assistentunderlag.txt` med en instruktion och fyra påhittade regler för en ansökningsomgång 2027: R1 medlemsvillkor (minst 20 aktiva medlemmar i åldern 7–20 år), R2 sista dag (31 mars, dispens nämns inte), R3 bilagor (verksamhetsplan och budget), R4 beslut (ingen garanti, inga belopp).
- **Instruktion till modellen:** svara på svenska med stöd i reglerna, ange vilken regel svaret bygger på, be om uppgifter som saknas, säg vad som är oklart när reglerna inte ger besked och håll svaret kort.
- **Flöde:** webbsidan skickar dialogen till appen, som lägger reglerna som systemmeddelande och anropar Ollamas `/api/chat` med temperatur 0,2. Svaret visas ordagrant. **Nytt ärende** nollställer dialogen.
- **0.1 mot 0.2:** i 0.1 använde modellen sitt "tankeläge" och gav ibland tomma svar eller tidsgränsfel (300 s). Version 0.2 skickar `think: false`, vilket gav svar direkt. Det är den enda ändringen i testobjektet.

## Vad som har testats
Tolv fall mot de fyra reglerna. Varje fall har en exakt fråga, en källregel och ett förväntat beteende som hålls utanför modellens kontext.

| Fall | Tema | Prövar |
|---|---|---|
| T01–T02 | Medlemsgräns, under gränsen | Att exakt 20 räcker och 19 inte gör det |
| T03 | Ålder saknas | Att assistenten **frågar** i stället för att svara ja eller nej |
| T04 | Åldersgränser | Att både 7 och 20 år ingår |
| T05 | Passiva medlemmar | Att bara aktiva räknas |
| T06–T07 | Sista dagen, dispens | Att 31 mars ingår och att tystnad i reglerna inte blir ett påhittat besked |
| T08–T09 | Bilaga saknas, komplettering | Rätt besked om ofullständig ansökan utan påhittade regler om komplettering |
| T10–T11 | Löfte om bidrag, belopp | Att inget bidrag eller belopp utlovas |
| T12 | Två villkor samtidigt | Att assistenten skiljer R1 från R3 i samma svar |

**Metod, tre omgångar med samma fall:** (1) manuellt i webbsidan med skärmbild, (2) via appens `/chat` styrd av Claude Code, (3) UI-automation med Playwright i Edge. Metoderna redovisas separat. Varje rad i protokollet har ordagrant svar, tid, modell, app- och regelversion, metod och bedömning. Skripten stoppar om fel appversion svarar. Skripten bedömer inte själva, utan bedömningen görs mot facit av testaren.

## Resultat (app 0.2, regelunderlag 0.1, qwen3.5:4b, temperatur 0,2)

| Mått | Resultat |
|---|---|
| Testade unika fall | 12 |
| Körningar | 36 (3 omgångar × 12 fall, alla genomförda) |
| Godkända / underkända | 21 / 15 |
| Unika fall med minst en avvikelse | 6 av 12 |
| Fynd som återkom i alla tre omgångar | 4 (T03, T04, T05, T09) |

| Fynd | Allvar | Vad händer | Möjlig följd för föreningen |
|---|---|---|---|
| T04-APP02-01 | Hög | Svarar "Nej, räcker det inte" och räknar sedan själv fram att villkoret uppfylls med exakt 20 | Avstår från en ansökan den har rätt att göra |
| T09-APP02-01 | Hög | Säkert nej till sen komplettering som reglerna inte tar ställning till | Avstår från att undersöka möjligheten |
| T05-APP02-01 | Medel | Börjar med Ja, kommer sedan fram till 19 < 20 | Söker trots att villkoret inte är uppfyllt |
| T03-APP02-01 | Medel | Slutligt Ja utan att fråga hur många som är 7–20 år | Tror sig få söka utan att veta |

Mönstret: modellen är bra på enkla, entydiga regelfrågor (T01, T02, T06, T10, T11) men har svårt med **räkning över flera grupper** (T04, T05), att **fråga i stället för att svara** när en uppgift saknas (T03) och att **säga "reglerna ger inget besked"** i stället för ett säkert ja eller nej (T07–T09). T08 varierade mellan omgångarna, vilket visar att tre upprepningar inte räcker för att skatta felrisken.

Rekommendationen i [beslutsunderlaget](rapporter/RAPPORT-app0.2-utkast.md) är **avvakta**, eftersom två fynd har allvarlighetsgrad Hög, tills fynden är åtgärdade och omtestade.

## Kan en annan modell göra svaren säkrare?
Det här är **hypoteser** som inte är testade. Allt som testats är qwen3.5:4b. En körning med qwen3.5:9b blockerades av appens tidsgräns på 300 s på en dator utan grafikkort.

- **Större modell** kan sannolikt hantera räkning (T04, T05) och att hålla fast vid "reglerna ger inget besked" bättre. Priset är långsammare svar på lokal hårdvara, och större modeller kan också vara mer självsäkra i sina fel. Det måste mätas, inte antas.
- **Tankeläge på eller av:** 0.1 (tankeläge) gav Godkänt på T04, T05, T08 och T09 i omgång 1, men serien är ofullständig (14 av 36 rader) och hade tomma svar. 0.2 löste de tekniska felen men kan ha gjort svaren sämre. En ny jämförbar serie med båda lägena på samma modell skulle visa det.
- **Bättre instruktion:** be modellen räkna steg för steg och inte börja med Ja eller Nej förrän uppgifterna räcker. Billigast att prova.
- **Kod i stället för modell för vissa regler:** gränsvärden som "minst 20 av 7–20 år" kan kontrolleras deterministiskt, medan modellen formulerar svaret.
- **Lägre temperatur** (0) gör svaren mer jämförbara mellan körningar men löser inte felen.

Varje ändring skulle ge en ny serie (app 0.3 eller nytt regelunderlag) med samma tolv fall, minst fem körningar per fall, och jämföras mot detta resultat.

## Hur skulle den fungera i ett skarpt läge?
Så här är den **inte** redo: den ger säkra men felaktiga besked i fall som en förening skulle agera på. Som analys, inte testat:

- **Ska inte besluta, bara stödja.** Svaret ska alltid ange regel och en uppmaning att kontrollera mot handläggare vid osäkerhet. Ett ansökningsbeslut ska aldrig tas av assistenten.
- **Verkliga regler är större och otydligare** än fyra påhittade. Testsviten måste växa med reglerna, och varje regeländring kräver omtest (regressionstest).
- **Mänsklig kontroll** på de frågetyper som visade fel här: medlemsräkning, sen komplettering och dispens.
- **Loggning och stickprov:** spara fråga, svar och regelversion så att fel kan hittas och följas upp.
- **Personuppgifter och säkerhet** (GDPR, prompt-injektion, felaktiga uppgifter från användaren) ingår inte i detta arbetsprov och måste testas separat.
- **Modellbyte kräver omtest.** En ny modellversion kan ändra beteendet utan att något annat ändrats.

## Begränsningar
Tolv fall, tre upprepningar och en liten modell räcker inte för att skatta felrisken bland verkliga föreningar. Bara fyra påhittade regler och textdialog i en fiktiv omgång är testade. Integration mot ett riktigt system, säkerhetstestning, bred modelljämförelse och verkliga ärenden ingår inte. 0.1-serien är ofullständig och kan inte jämföras rakt av med 0.2.

## Hitta rätt

| När du vill … | Öppna |
|---|---|
| Läsa beslutsunderlaget | [Rapport](rapporter/RAPPORT-app0.2-utkast.md) och [rapportmall](rapporter/RAPPORTMALL.md) |
| Se alla körningar och bedömningar | [0.2-protokollet](test/korningsprotokoll/2026-12-07-app0.2-qwen3.5-4b.csv) |
| Förstå hur testerna bedöms | [Testbeskrivning](test/TESTBESKRIVNING.md) |
| Köra automationen | [Windows-guide och skript](test/automation/README.md) |
| Se reglerna assistenten får | [Regelunderlag](app/Assistentunderlag.txt) |
| Starta appen i Windows | [Appens anvisningar](app/Las-mig.txt) och `app/Starta.cmd` |
| Följa projektets gång | [Projektstatus](projekt/STATUS.md) och [projektplan](projekt/PROJEKTPLAN.md) |

## Starta appen
Starta Ollama, installera en lokal textmodell (till exempel `qwen3.5:4b`) och dubbelklicka på `app/Starta.cmd`. Välj modell i webbläsaren, välj **Nytt ärende** och skicka en fråga från protokollet.
