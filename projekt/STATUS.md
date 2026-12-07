# Projektstatus
7 december 2026. Uppdatera datum och belägg efter varje arbetspass.

| Del | Status och belägg |
|---|---|
| Lokal app och regler 0.1 | Appen startade på Johans Windows-dator efter installation av Python 3.14.10. Ollama 0.40.21 svarar. GitHub-källorna på main hade commit 347f65a vid start. Den uppackade lokala mappen saknar .git och därmed commit-ID. Efter första körningen jämfördes app/Assistentunderlag.txt, app/assistent.py och app/index.html med GitHubs blobhashar: exakt matchning. app/Starta.cmd matchar efter normalisering av radslut (LF lokalt, CRLF på GitHub); inga andra innehållsskillnader påvisade i de fyra filerna. Regelunderlaget som visas i appen är 0.1. |
| M1. Första lokala svaret | Genomfört 7 december 2026 kl. 11:32:22 med qwen3.5:4b, temperatur 0,2. Ordagrant svar i [4b-protokollet](../test/korningsprotokoll/2026-12-07-qwen3.5-4b.csv) bekräftat mot Johans inklistrade apptext. Modell-ID: d8b0f5e9760c enligt `ollama list`. |
| Tidigare tekniskt försök | T03 med qwen3.5:9b (ID 6488c96fa5fa) fick inget modellsvar inom appens gräns på 300 sekunder. Feltext och cirka-tid finns i ett [separat 9b-protokoll](../test/korningsprotokoll/2026-12-07-qwen3.5-9b.csv), utfall Blockerat. Ollama svarade vid efterkontroll och visade modellen på CPU; exakt orsak till tidsgränsen är inte fastställd. |
| Testdesign | Tolv fall med källregler och förväntat beteende finns. QA-kollegan granskade T01–T12 mot R1–R4 efter T01-körningen; inga ändringar i fråga, facit eller regelversion. Facit 0.1 behålls för 4b-serien. Johan har diskuterat T01 och T02; M2:s kriterium om hans genomgång av samtliga fall återstår. |
| Baslinje | T01/omgång 1 är Godkänt (12:30:15), T03/omgång 1 är Underkänt; övriga 34 rader är Ej kört. Den blockerade 9b-körningen tillhör en egen modellserie. |
| Projektmiljö | ChatGPT och privat GitHub-repo Zion8a/bidragsassistenten används. Tomma [testmallen](../test/Testprotokoll.csv) är oförändrad. |
| Kundarbete | Idéstadium. Ingen verifierad betalningsvilja. |

## Arbetspass 7 december 2026 – Johan och QA-kollegan
- **App/regel:** 0.1/0.1 enligt appen. Ursprunglig main-commit 347f65a; den uppackade lokala mappen saknar Git-commit, men de fyra körfilerna jämfördes i efterhand med GitHub via `git hash-object` (Starta.cmd har LF lokalt och CRLF på GitHub). **Modell:** qwen3.5:4b, ID d8b0f5e9760c; separat blockerat försök med qwen3.5:9b, ID 6488c96fa5fa.
- **Gjort:** Kontrollerade Ollama och installerad modell, installerade Python för appstart, dokumenterade ett blockerat 9b-försök och fick första verkliga svar från 4b i nytt ärende på exakt T03-frågan. Granskade T01 och T02 mot R1. Johan körde även T01/omgång 1 med qwen3.5:4b.
- **Belägg:** 4b-svaren och tiderna 11:32:22 (T03/omgång 1) och 12:30:15 (T01/omgång 1) står i 4b-protokollet. 9b-felet står i T03/omgång 1 i 9b-protokollet. Svaren och felet finns i projektchattens skärmbilder.
- **Bedömning:** Johan bedömde först 4b-svaret Godkänt med stöd i R1. Vid gemensam granskning blev utfallet Underkänt, allvarlighetsgrad Medel, fynd T03-4B-01: frågan om alla 23 har rätt ålder är inte avgörande eftersom minst 20 räcker. Inget felaktigt avslagsbesked har observerats. Möjlig följd är extra kontakt eller missförstånd om villkoret.
- **Öppet:** M2:s gemensamma genomgång återstår. Efter Johans önskemål fortsätter vi med modellkörningar; QA-kollegan har kontrollerat befintligt facit mot R1–R4 och låst det utan ändringar för denna serie. T01 kördes medan M2 fortfarande var öppen; detta dokumenteras som ordningsavvikelse utan ändrat facit. Den lokala ZIP-mappen har ingen commit; filjämförelsen är en efterkontroll och ger inte en historisk commit för T03.
- **Nästa steg:** Fortsätt med T02/omgång 1 med samma 4b-modell och dokumentera det första svaret; gemensam riskgenomgång av återstående fall kan göras efter de faktiska svaren. Nya körningar görs i separata ärenden med samma valda 4b-modell och temperatur.
