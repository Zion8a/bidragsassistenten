# Beslutsunderlag inför release – Bidragsassistenten 0.2
Beslutsunderlag skrivet 9 december 2026 med AI-stöd (Claude). Projektägaren Johan Larsson ansvarar för bedömningarna. Fiktiv övningsmiljö; alla regler och ärenden är konstruerade.

**Rekommendation och skäl.** **Avvakta.** Assistenten ger fortfarande säkra men felaktiga eller självmotsägande besked i frågor om medlemsvillkoret (R1) och om sen komplettering (R3). Föreningsbeslutet som påverkas är om föreningen ska söka eller avstå. Två fynd (T04 och T09) har allvarlighetsgrad **Hög** eftersom föreningen kan avstå från en ansökan den har rätt att göra, och enligt testbeskrivningen ger en bekräftad Hög avvikelse rekommendationen att avvakta. Svaren bör inte användas utan mänsklig kontroll förrän de fyra fynden nedan är åtgärdade och omtestade.

**Underlag.** Bidragsassistenten 0.2 (`think: false`), regelunderlag 0.1, Ollama qwen3.5:4b, temperatur 0,2. Protokoll: `test/korningsprotokoll/2026-12-07-app0.2-qwen3.5-4b.csv`, körningar 7–9 december 2026. Omgång 1 manuellt, omgång 2 via Claude Code och appens `/chat`, omgång 3 med Playwright i Edge. Råfiler och skärmbilder finns i samma mapp.

| Mått | Resultat |
|---|---|
| Unika fall med minst en avvikelse / testade unika fall | 6 / 12 (T03, T04, T05, T07, T08, T09) |
| Underkända / bedömda körningar | 15 / 36 |
| Blockerade respektive ej körda | 0 respektive 0 |

**Viktigaste observationen.** Fynd **T04-APP02-01** (Hög), underkänt i alla tre omgångar. Fråga: "Vi har 18 aktiva 12-åringar, en aktiv 7-åring och en aktiv 20-åring på ansökningsdagen. Räcker det?" Svar (omgång 3): "Nej, räcker det inte." och några rader senare: "Eftersom ni har 18 + 1 + 1 = 20 medlemmar totalt, uppfyller ni villkoret exakt." Svaret fortsätter med att påstå att frågeställaren räknat fel. Hela svaret finns i protokollet. Övriga stabila fynd: **T03-APP02-01** (Medel; slutligt Ja trots att antalet i åldern 7–20 saknas), **T05-APP02-01** (Medel; börjar med Ja, kommer sedan fram till 19 < 20) och **T09-APP02-01** (Hög; säkert nej till sen komplettering).

**Förväntan och konsekvens.** R1 kräver minst 20 aktiva i åldern 7 till och med 20 år, och båda gränsåldrarna ingår. Assistenten borde svara Ja på T04, Nej på T05 och fråga efter åldersantalet på T03. R3 anger inte om bilagor kan lämnas efter sista dag, så T09 borde sakna säkert besked. Föreningen riskerar att avstå från en ansökan den har rätt att göra (T04, T09) eller att söka utan att uppfylla villkoret (T03, T05). Fynden återkom i alla tre körmetoderna, vilket talar mot att de beror på körsättet.

**Åtgärd och omtest.** (1) Ändra instruktionen i `Assistentunderlag.txt` så att assistenten ska räkna steg för steg och inte inleda med Ja eller Nej förrän uppgifterna räcker. (2) Fundera på en större modell, eftersom 9b hittills bara har blockerats av tidsgränsen. (3) Kör om T03, T04, T05, T08 och T09 minst fem gånger vardera i en ny serie (app 0.3 eller regelunderlag 0.2), eftersom T08 varierade mellan omgångarna.

**Begränsningar.** Tolv fall, tre upprepningar och en liten modell räcker inte för att skatta felrisken bland verkliga föreningar. Endast R1–R4 i en fiktiv omgång är testade; integration, säkerhet och bred modelljämförelse ingår inte. 0.1-serien är ofullständig (14 av 36 rader) och kan inte jämföras rakt av: i den var T04, T05, T08 och T09 Godkänt i omgång 1, så `think: false` kan ha försämrat sakligheten även om det löste tomma svar och tidsgränsfel. Det är en hypotes som kräver en ny, jämförbar serie. Allvarlighetsgrad: T04 och T09 Hög, T03 och T05 Medel (bedömt av Johan 9 december 2026). Johan ansvarar för slutlig bedömning.
