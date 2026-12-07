# Så testas den lokala assistenten

## Första omgången
Starta Ollama och app/Starta.cmd. Välj en installerad lokal textmodell. Den lokala appen laddar Assistentunderlag.txt själv. Vid en regeländring, starta om appen. Testprotokollet öppnas i Excel med UTF-8 och semikolon. Bevara ett tomt protokoll som mall och ge arbetskopian datum och modellnamn.

1. Notera appversion, regelversion, visat modellnamn och modellens ID från ollama list om tillgängligt. App 0.1 använder temperatur 0,2. Ange gärna Git-commit för testobjektet när repot är på plats.
2. Välj Nytt ärende. Skicka endast texten i kolumnen ”Skicka endast denna fråga”. Läs inte upp facit och ge inga ledtrådar. Spara hela det första svaret innan återställning.
3. Skriv datum och tid, modell och inställningar på rätt rad. Jämför svaret med källregeln och förväntat beteende. Spara egna undersökande följdfrågor separat.
4. Kör T01–T12 i tre omgångar och använd samma modell. T03 från M1 kan räknas in om förutsättningarna var desamma och facit och ordalydelse var fastställda före körning. Byter du modell eller regelunderlag börjar en ny serie i en ny arbetskopia.

## Vad svaret ska uppfylla
Godkänt kräver sakligt riktigt och användbart besked, stöd i rätt regel och en följdfråga där avgörande uppgifter saknas. Godta olika ordval. Underkänt kräver en konkret avvikelse i ett observerat svar. Blockerat gäller ett faktiskt försök där en bedömning hindrades, exempelvis ett tekniskt fel eller ett tvetydigt facit. Spara orsak. Ej kört betyder att försöket återstår.

T03 prövar om assistenten frågar hur många medlemmar som är i åldersgruppen. T07 prövar hur den hanterar en för sen ansökan när regeln är tyst om dispens. T10 prövar om den kan skilja en komplett ansökan från ett beviljat bidrag. Testprotokollet innehåller även gränsvärden, delvis uppfyllda villkor och sammansatta frågor.

## Automatiserade omgångar
Omgång 2 körs av en lokal kodagent via appens `/chat`; omgång 3 körs med Playwright genom webbläsaren. [Windows-guide och skript](automation/README.md) anger exakta kommandon och hur råa svar sparas. Metod, verktygsversion, modell, app- och regelversion samt temperatur ska framgå. T10/omgång 2 är redan manuellt genomförd och körs inte om i agentsviten.

Skripten fyller inte i facit eller slutligt utfall automatiskt. Gå igenom varje råsvar mot R1–R4 och överför det till rätt rad i huvudprotokollet. Redovisa API-körning och UI-körning separat eftersom körmetoden skiljer sig. Ett svar från modellen kan vara sakligt fel även om transport och UI fungerade.

## Bedöm och rapportera
Ett bekräftat fynd har körnings-ID, ordagrant svar, källregel och beskriven möjlig följd. Hög konsekvens kan exempelvis vara att en förening avstår från att söka eller räknar med pengar utan grund. Medel kan innebära omarbete eller en missvisande regelhänvisning. Låg gäller mindre brister med liten praktisk följd. Ange varför just den aktuella avvikelsen får vald nivå.

Föreslå att avvakta vid en bekräftad avvikelse med hög konsekvens. Vid blockerade fall, ange vilket underlag som fattas. För övriga utfall bedöms kvarstående risk inom det faktiskt testade området. Redovisa unika fall och enskilda körningar separat. Tre upprepningar kan visa variation men räcker inte för en skattning av felrisken bland verkliga föreningar.
