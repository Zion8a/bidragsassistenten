# Tre omgångar för app 0.2 på Johans Windows-dator

Testobjektet i denna mapp är Bidragsassistenten **0.2** (`think: false`), regelunderlag 0.1, Ollama `qwen3.5:4b` och temperatur 0,2. Frågorna läses från `test/korningsprotokoll/2026-12-07-app0.2-qwen3.5-4b.csv`. 0.1-serien är pausad och dess protokoll och råfiler ändras inte. Båda skripten kräver `--app-version 0.2`. Starta appen från **denna** mapp; webbsidan ska visa App 0.2 · Regelunderlag 0.1. Ändra inte frågorna, appen eller reglerna mellan omgångarna. Starta alltid den lokala appen från samma aktuella projektkopia. Varje anrop innehåller bara en fråga och ingen tidigare dialog. Facit skickas aldrig till testobjektet.

I 0.2-serien är alla 36 rader Ej kört från början, även T10/omgång 2. Inga resultat från 0.1-serien förs över. Omgång 1 görs manuellt i appens webbsida. Omgång 2 styrs av en lokal kodagent (Codex eller Claude Code) som kör `agent_api.py` mot appens `/chat`. Det testar appens server och modellkoppling utan webbläsarens formulär. Omgång 3 styrs av `playwright_ui.py` i Microsoft Edge: klick på **Nytt ärende**, val av modell, ifylld fråga och **Skicka**, med skärmbild per fall. Samma backend och modell används men körmetoden skiljer sig. Redovisa metoderna separat i analysen.

## Förbered

1. Använd mappen `bidragsassistenten-app0.2`. Originalmappen `bidragsassistenten-main` innehåller app 0.1 och ska inte användas för denna serie.
2. Öppna mappen i VS Code. IntelliJ:s terminal fungerar också för samma PowerShell-kommandon. Kontrollera att `test/korningsprotokoll/2026-12-07-app0.2-qwen3.5-4b.csv` har 36 rader och att de rader du ska köra står som Ej kört.
3. Starta Ollama och dubbelklicka `app/Starta.cmd` **i denna mapp**. Låt startfönstret vara öppet. Kopiera hela adressen som börjar `http://127.0.0.1:`; porten kan ändras vid varje start. Stäng den gamla appinstansen så du vet vilken version som testas. Sidhuvudet ska visa **App 0.2 · Regelunderlag 0.1**.
4. Öppna en PowerShell-terminal i projektets rotmapp. Byt ut `PORT` nedan mot siffrorna i startfönstret. Kör inte båda omgångarna samtidigt.

## Versionskontroll i skripten

Båda skripten läser appens startsida på angiven `--url` innan råfil skapas och innan någon testfråga skickas. Om sidhuvudet inte slutar exakt med **App 0.2 · Regelunderlag 0.1**, eller om ingen app svarar, stoppar skriptet med en feltext. Ingen råfil skapas och ingen modellfråga skickas. `playwright_ui.py` kontrollerar dessutom sidhuvudet som det visas i Edge.

## Omgång 1: manuellt i webbsidan

Klicka på **Nytt ärende**, kontrollera att endast "Redo" visas, välj `qwen3.5:4b`, klistra in exakt fråga från protokollet och klicka på **Skicka**. Ta en skärmbild med fråga, första svar, modell och tid. Ett fall per nytt ärende; ställ inga följdfrågor.

## Omgång 2: Codex eller Claude Code som lokal testoperatör

Använd en Codex-session som kör **på din Windows-dator** i projektmappen, exempelvis i VS Code. En molnsession når inte appens `127.0.0.1`. Claude Code på samma dator kan följa samma instruktion. Ge agenten denna uppgift:

> Läs projekt/STATUS.md, test/TESTBESKRIVNING.md och test/automation/README.md. Kör endast Ej kört-rader i omgång 2 med `test/automation/agent_api.py` mot den redan startade lokala appen och `qwen3.5:4b`. Börja med T01 och spara rådata i en ny fil. Kontrollera att exakt en fråga skickats, att svaret är ordagrant sparat och att facit inte ingick i anropet. Kör sedan återstående fall och hoppa över T01. Gör en föreslagen bedömning mot `app/Assistentunderlag.txt` rad för rad, med möjlig följd för föreningen. Bevara blockerade försök och skilj tekniska fel från regelavvikelser. Ändra inte app, regler eller frågetexter. Visa mig evidens och bedömning innan 0.2-protokollet ändras. Ändra aldrig 0.1-protokollet.

Agentens första kommando i PowerShell:

```powershell
py -3 test\automation\agent_api.py --url http://127.0.0.1:PORT --app-version 0.2 --case T01 --output test\korningsprotokoll\app02-agent-r2-T01.csv
```

Efter att T01:s svar har granskats kör agenten återstående rader. `--skip T01` behövs om T01 fortfarande står som Ej kört i 0.2-protokollet:

```powershell
py -3 test\automation\agent_api.py --url http://127.0.0.1:PORT --app-version 0.2 --skip T01 --output test\korningsprotokoll\app02-agent-r2-resten.csv
```

Skriptet använder Pythons standardbibliotek och appens egen `/models` och `/chat`. Det kräver ingen OpenAI- eller Claude-API-nyckel; endast den kodagent du väljer använder sitt eget konto. Varje lyckad rad markeras i råfilen **Svar finns – bedöm manuellt**. Ett faktiskt anropsfel sparas som **Blockerat – granska feltext**. Dessa är tekniska råstatusar, inte slutlig regelbedömning.

## Omgång 3: Playwright i Edge

Installera Playwright i en lokal virtuell Python-miljö från projektmappens PowerShell-terminal. Edge finns redan på Johans dator; skriptet väljer den installerade Edge-kanalen och behöver ingen separat Chromium-nedladdning.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install playwright
```

Kör gärna T01 först i ett synligt Edge-fönster och kontrollera skärmbilden:

```powershell
.\.venv\Scripts\python.exe test\automation\playwright_ui.py --url http://127.0.0.1:PORT --app-version 0.2 --case T01 --output test\korningsprotokoll\app02-playwright-r3-T01.csv
```

Kör sedan de övriga elva fallen:

```powershell
.\.venv\Scripts\python.exe test\automation\playwright_ui.py --url http://127.0.0.1:PORT --app-version 0.2 --skip T01 --output test\korningsprotokoll\app02-playwright-r3-resten.csv
```

För varje fall skapas en rad med första svar eller feltext, lokal sluttid, appens statusrad, metod och verktygsversion samt en PNG-bild i en mapp med samma namn som CSV-filen plus `-bilder`. En lyckad UI-rad innebär att svaret **kan bedömas**; den innebär inte automatiskt Godkänt enligt regeln. Om inget skickades är teknisk status **Ej kört**, inte Blockerat. Filer skrivs aldrig över: välj nytt filnamn om du försöker igen.

## Granskning och överföring

Öppna råfilerna med semikolon som avgränsare och UTF-8. Kontrollera för varje rad frågans exakta text, första svar, skärmbild (UI), tid och regel R1–R4. Skriv sedan ordagrant svar och motiverat **Godkänt**, **Underkänt** eller **Blockerat** på motsvarande rad i 0.2-protokollet `test/korningsprotokoll/2026-12-07-app0.2-qwen3.5-4b.csv`. För över ett faktiskt fel utan svar som Blockerat; lämna Ej kört om inget anrop skedde. Lägg inte ihop svar från olika körmetoder utan att metoden framgår. Uppdatera `projekt/STATUS.md` efter passet.

Körningarna görs på Johans dator. Skripten är förberedda och kan kontrolleras utan Ollama, men deras verkliga modellsvar och Edge-beteende måste observeras där innan resultat kan rapporteras. Ett agentförslag till bedömning är ett granskningsstöd; Johan ansvarar för slutlig QA-bedömning och när arbetsprovet visas.
