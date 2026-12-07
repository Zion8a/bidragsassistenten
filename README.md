# Bidragsassistenten
Ett svenskt QA-arbetsprov om en lokal AI-assistent för föreningar. Alla ärenden och regler är fiktiva. En förening ska kunna få veta om den uppfyller ett visst villkor, få en relevant följdfråga när uppgifter saknas och förstå när ett säkert besked saknar stöd.

**Projektägare:** Johan Larsson. **Testobjekt:** Bidragsassistenten 0.1 med Ollama. **Läge 7 december 2026:** Första passet genom tolv fall är genomfört med qwen3.5:4b. Resterande körningar och slutrapport återstår; se statusfilen för aktuellt läge.

## Hitta rätt

| När du vill … | Öppna |
|---|---|
| Starta projektet i ChatGPT och GitHub | [Startguide](projekt/START-HAR.md) |
| Förstå mål, avgränsning, milstolpar och kundidé | [Projektplan](projekt/PROJEKTPLAN.md) |
| Ge den nya projektchatten instruktioner | [Projektinstruktioner](projekt/PROJEKTINSTRUKTIONER.txt) |
| Starta appen i Windows | [Appens anvisningar](app/Las-mig.txt) och sedan Starta.cmd i samma mapp |
| Se vilka regler assistenten faktiskt får | [Regelunderlag](app/Assistentunderlag.txt) |
| Genomföra och bedöma körningarna | [Testbeskrivning](test/TESTBESKRIVNING.md) och [testprotokoll](test/Testprotokoll.csv) |
| Automatisera omgång 2 och 3 | [Windows-guide och skript](test/automation/README.md) |
| Skriva rapport eller lämna över arbetet | [Rapportmall](rapporter/RAPPORTMALL.md) och [projektstatus](projekt/STATUS.md) |

## Första körningen
Starta Ollama och dubbelklicka på `app/Starta.cmd`. Välj en installerad lokal textmodell i webbläsaren. Skicka fråga T03 från protokollet. Kopiera det första svaret ordagrant innan du väljer **Nytt ärende**. Startrepliken ”Redo” visas av appen. Det första beviset på modellkontakt är ett svar på en skickad fråga.
