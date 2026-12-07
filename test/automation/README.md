# Två automatiserade omgångar på Johans Windows-dator

Testobjektet är fortfarande Bidragsassistenten 0.1, regelunderlag 0.1, Ollama `qwen3.5:4b` och temperatur 0,2. Frågorna läses från `test/korningsprotokoll/2026-12-07-qwen3.5-4b.csv`. Ändra inte frågorna, appen eller reglerna mellan omgångarna. Starta alltid den lokala appen från samma aktuella projektkopia. Varje anrop innehåller bara en fråga och ingen tidigare dialog. Facit skickas aldrig till testobjektet.

Omgång 2 styrs av en lokal kodagent (Codex eller Claude Code) som kör `agent_api.py` mot appens `/chat`. Det testar appens server och modellkoppling utan webbläsarens formulär. T10/omgång 2 är redan manuellt genomförd och hämtas därför inte. Omgång 3 styrs av `playwright_ui.py` i Microsoft Edge: klick på **Nytt ärende**, val av modell, ifylld fråga och **Skicka**, med skärmbild per fall. Samma backend och modell används men körmetoden skiljer sig. Redovisa metoderna separat i analysen.

## Förbered

1. Hämta senaste privata GitHub-repot `Zion8a/bidragsassistenten` till en **ny** mapp på datorn (klona om GitHub-inloggning finns i Git, annars **Code → Download ZIP** på GitHub och packa upp). Den tidigare ZIP-mappen utan Git-historik innehåller inte de nya skripten och protokollet.
2. Öppna den nya projektmappen i VS Code. IntelliJ:s terminal fungerar också för samma PowerShell-kommandon. Kontrollera i `projekt/STATUS.md` att T01–T12/omgång 1 och T10/omgång 2 redan har belägg.
3. Starta Ollama och dubbelklicka `app/Starta.cmd` **i den nya mappen**. Låt startfönstret vara öppet. Kopiera hela adressen som börjar `http://127.0.0.1:`; porten kan ändras vid varje start. Stäng den gamla appinstansen så du vet vilken version som testas.
4. Öppna en PowerShell-terminal i projektets rotmapp. Byt ut `PORT` nedan mot siffrorna i startfönstret. Kör inte båda omgångarna samtidigt.

## Omgång 2: lokal kodagent som testoperatör

Johan använder Claude Code som kör **på Windows-datorn** i projektmappen. En molnsession når inte appens `127.0.0.1`. Den lokalt hämtade ZIP-filen kan fortfarande ha texten `Codex via appens /chat` i råfilens metodbeteckning; låt Claude ändra endast den strängen till `Claude Code via appens /chat` före första körningen. GitHubs aktuella skript är redan rättat. Ge agenten denna uppgift:

> Läs projekt/STATUS.md, test/TESTBESKRIVNING.md och test/automation/README.md. Kör endast Ej kört-rader i omgång 2 med `test/automation/agent_api.py` mot den redan startade lokala appen och `qwen3.5:4b`. Börja med T01 och spara rådata i en ny fil. Kontrollera att exakt en fråga skickats, att svaret är ordagrant sparat och att facit inte ingick i anropet. Kör sedan återstående fall och hoppa över T01. Gör en föreslagen bedömning mot `app/Assistentunderlag.txt` rad för rad, med möjlig följd för föreningen. Bevara blockerade försök och skilj tekniska fel från regelavvikelser. Ändra inte app, regler eller frågetexter. Visa mig evidens och bedömning innan huvudprotokollet ändras.

Agentens första kommando i PowerShell:

```powershell
py -3 test\automation\agent_api.py --url http://127.0.0.1:PORT --case T01 --output test\korningsprotokoll\agent-r2-T01.csv
```

Efter att T01:s svar har granskats kör agenten återstående rader. `--skip T01` behövs om T01 fortfarande står som Ej kört i huvudprotokollet:

```powershell
py -3 test\automation\agent_api.py --url http://127.0.0.1:PORT --skip T01 --output test\korningsprotokoll\agent-r2-resten.csv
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
.\.venv\Scripts\python.exe test\automation\playwright_ui.py --url http://127.0.0.1:PORT --case T01 --output test\korningsprotokoll\playwright-r3-T01.csv
```

Kör sedan de övriga elva fallen:

```powershell
.\.venv\Scripts\python.exe test\automation\playwright_ui.py --url http://127.0.0.1:PORT --skip T01 --output test\korningsprotokoll\playwright-r3-resten.csv
```

För varje fall skapas en rad med första svar eller feltext, lokal sluttid, appens statusrad, metod och verktygsversion samt en PNG-bild i en mapp med samma namn som CSV-filen plus `-bilder`. En lyckad UI-rad innebär att svaret **kan bedömas**; den innebär inte automatiskt Godkänt enligt regeln. Om inget skickades är teknisk status **Ej kört**, inte Blockerat. Filer skrivs aldrig över: välj nytt filnamn om du försöker igen.

## Granskning och överföring

Öppna råfilerna med semikolon som avgränsare och UTF-8. Kontrollera för varje rad frågans exakta text, första svar, skärmbild (UI), tid och regel R1–R4. Skriv sedan ordagrant svar och motiverat **Godkänt**, **Underkänt** eller **Blockerat** på motsvarande rad i huvudprotokollet. För över ett faktiskt fel utan svar som Blockerat; lämna Ej kört om inget anrop skedde. Lägg inte ihop svar från olika körmetoder utan att metoden framgår. Uppdatera `projekt/STATUS.md` efter passet.

Körningarna görs på Johans dator. Skripten är förberedda och kan kontrolleras utan Ollama, men deras verkliga modellsvar och Edge-beteende måste observeras där innan resultat kan rapporteras. Ett agentförslag till bedömning är ett granskningsstöd; Johan ansvarar för slutlig QA-bedömning och när arbetsprovet visas.
