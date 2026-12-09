# Bidragsassistenten – QA-arbetsprov för en lokal AI-assistent

**In English:** A QA portfolio project that tests a small local AI assistant (Ollama, qwen3.5:4b) answering questions about a *fictional* grant scheme for associations. 12 test cases × 3 rounds (manual, API-driven with Claude Code, and UI automation with Python + Playwright in Edge) = 36 runs against app version 0.2. Result: 21 passed, 15 failed, with four findings that reproduced in all three rounds. The assistant sometimes gives a confident but wrong or self-contradictory answer about a membership rule or about late submissions. All rules, cases and associations are invented. Decision report: [rapporter/RAPPORT-app0.2-utkast.md](rapporter/RAPPORT-app0.2-utkast.md) (Swedish).

---

Ett svenskt arbetsprov i mjukvarutestning. Testobjektet är en lokal AI-assistent som svarar på frågor om ett **fiktivt** aktivitetsbidrag för föreningar. Alla regler, ärenden och föreningar är påhittade. Assistenten ska kunna säga om en förening uppfyller ett villkor, ställa en relevant följdfråga när uppgifter saknas och inte ge säkra besked som saknar stöd i reglerna.

**Projektägare och testare:** Johan Larsson. Testobjektet och testskripten är byggda med AI-stöd (ChatGPT och Claude Code). Testdesign, körning, bedömning och analys är gjorda och granskade av projektägaren.

## Resultat i korthet (app 0.2, regelunderlag 0.1, qwen3.5:4b, temperatur 0,2)

| Mått | Resultat |
|---|---|
| Testade unika fall | 12 (R1–R4: medlemsvillkor, sista dag, bilagor, beslut) |
| Körningar | 36 (3 omgångar × 12 fall, alla genomförda) |
| Godkända / underkända | 21 / 15 |
| Unika fall med minst en avvikelse | 6 av 12 |
| Fynd som återkom i alla tre omgångar | 4 (T03, T04, T05, T09) |

| Fynd | Allvar | Vad händer | Möjlig följd för föreningen |
|---|---|---|---|
| T04-APP02-01 | Hög | Svarar "Nej, räcker det inte" och räknar sedan själv fram att villkoret uppfylls med exakt 20 | Avstår från en ansökan den har rätt att göra |
| T05-APP02-01 | Medel | Börjar med Ja, kommer sedan fram till 19 < 20 | Söker trots att villkoret inte är uppfyllt |
| T03-APP02-01 | Medel | Slutligt Ja utan att fråga hur många som är 7–20 år | Tror sig få söka utan att veta |
| T09-APP02-01 | Hög | Säkert nej till sen komplettering som reglerna inte tar ställning till | Avstår från att undersöka möjligheten |

Läs hela underlaget i [beslutsunderlaget](rapporter/RAPPORT-app0.2-utkast.md). Rekommendationen är **avvakta** (två fynd har allvarlighetsgrad Hög) tills fynden är åtgärdade och omtestade.

## Så är arbetet gjort
- **Testdesign:** tolv fall med källregel och förväntat beteende, bedömda mot fyra regler (R1–R4). Facit hålls utanför testobjektets kontext.
- **Omgång 1, manuellt:** frågan skickas i webbsidan, i nytt ärende, och första svaret sparas ordagrant.
- **Omgång 2, API:** en lokal kodagent kör `test/automation/agent_api.py` mot appens `/chat`.
- **Omgång 3, UI-automation:** `test/automation/playwright_ui.py` styr Edge med Playwright, med skärmbild per fall.
- **Spårbarhet:** varje rad i protokollet har ordagrant svar, tid, modell, app- och regelversion, metod och bedömning. Skripten stoppar om fel appversion svarar.
- **Appversioner:** 0.1 (pausad efter 14 av 36 rader) och 0.2 (`think: false`, som löste tomma svar och tidsgränsfel).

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
