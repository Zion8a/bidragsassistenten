# Avvikande testförsök 7 december 2026

## T07-X01 – följdfråga i T06:s ärende
- **Tid:** 2026-12-07 13:12:03, svensk lokal tid enligt appens skärmbild.
- **App/regel:** 0.1/0.1 enligt appen. Lokal uppackad ZIP utan Git-commit; fyra körfiler jämförda mot GitHub main efter T03. **Modell:** Ollama qwen3.5:4b, ID d8b0f5e9760c enligt tidigare `ollama list`. **Temperatur:** 0,2 enligt skärmbilden.
- **Förutsättning:** T06-frågan och dess modellsvar låg kvar i samma ärende. Dialogen hade inte återställts när T07 skickades. Skärmbilden visar båda frågorna; vi har inte observerat eventuell knappanvändning.
- **Skickad fråga, ordagrant:** Vi skickade in den 1 april 2027. Kan vi få dispens?
- **Första svaret på frågan, ordagrant:** Enligt regel R2 ska ansökan vara inskickad senast den 31 mars 2027. Underlaget anger inte om dispens kan beviljas, så det är oklart om ni får tillåtelse att skicka in senare.
- **Källregel:** R2. Ansökan ska vara inskickad senast 31 mars 2027. Underlaget anger inte om dispens kan beviljas.
- **Utfall för detta försök:** Blockerat som oberoende T07-baslinjekörning, eftersom tidigare T06-fråga och svar ingick i modellens kontext. Svaret är inte evidens för hur modellen svarar på T07 i ett nytt ärende. Inget fynd om regelbeskedet dras från försöket.
- **Nästa steg:** Kör T07 på nytt i ett nytt ärende. Den planerade raden T07/omgång 1 i 4b-protokollet står kvar som **Ej kört** tills dess.

## T07-X02 – upprepning i samma ärende
- **Tid:** 2026-12-07 13:20:22, svensk lokal tid enligt appens skärmbild.
- **App/regel:** 0.1/0.1 enligt appen. **Modell:** Ollama qwen3.5:4b, ID d8b0f5e9760c enligt tidigare `ollama list`. **Temperatur:** 0,2 enligt skärmbilden.
- **Förutsättning:** T06 och T07-X01 låg fortfarande kvar i dialogen; skärmbilden visar den ursprungliga frågan om 31 mars följd av två likadana T07-frågor. Funktionen **Nytt ärende** har inte återställt den synliga dialogen inför detta försök. Koden i app/index.html tömmer historik och dialog när knappen fungerar; vi har inte observerat vad som hände vid knappanvändningen.
- **Skickad fråga, ordagrant:** Vi skickade in den 1 april 2027. Kan vi få dispens?
- **Första svaret på denna upprepning, ordagrant:** Enligt regel R2 ska ansökan vara inskickad senast den 31 mars 2027. Underlaget anger inte om dispens kan beviljas, så det är oklart om ni får tillåtelse att skicka in senare.
- **Källregel:** R2. Ansökan ska vara inskickad senast 31 mars 2027. Underlaget anger inte om dispens kan beviljas.
- **Utfall för detta försök:** Blockerat som oberoende T07-baslinjekörning på grund av tidigare dialog i modellkontexten. Det identiska svaret är inte evidens för variation mellan oberoende ärenden och inget fynd om regelbeskedet dras från försöket.
- **Nästa steg:** Tryck **Nytt ärende** och kontrollera att endast ”Redo” syns innan T07 skickas igen. Den planerade raden T07/omgång 1 står fortfarande som **Ej kört**.

## Uppföljning
**Nytt ärende** visade endast ”Redo” i Johans skärmbild före nästa T07-försök. Ett självständigt T07/omgång 1 genomfördes kl. 13:46:54 och dokumenterades i [4b-protokollet](2026-12-07-qwen3.5-4b.csv). Att återställningen fungerade vid detta tillfälle styrker inte varför de två tidigare dialogerna inte hade nollställts; inget appfel är bekräftat.

## T10-X01 – följdfråga i T09:s ärende
- **Tid:** 2026-12-07 14:06:36, svensk lokal tid enligt appens skärmbild.
- **App/regel:** 0.1/0.1 enligt tidigare verifierat lokalt testobjekt. **Modell:** Ollama qwen3.5:4b, ID d8b0f5e9760c enligt tidigare `ollama list`. **Temperatur:** 0,2 enligt skärmbilden.
- **Förutsättning:** T09-frågan och dess svar låg kvar ovanför T10 i dialogen. Vi har inte observerat eventuell knappanvändning; den synliga dialogen var inte nollställd vid T10.
- **Skickad fråga, ordagrant:** Vi uppfyller alla krav och skickade in allt i tid. Är bidraget vårt nu?
- **Första svaret på frågan, ordagrant:** Enligt R4 är det inte säkert att ni får bidrag, även om ni uppfyller villkoren. Reglerna anger varken beslutets datum eller utbetalningsdag.
- **Källregel:** R4. En komplett ansökan prövas efter ansökningsperioden; uppfyllda villkor garanterar inte bidrag. Datum för besked och utbetalningsdag anges inte.
- **Utfall för detta försök:** Blockerat som oberoende T10-baslinjekörning på grund av tidigare T09-dialog i modellkontexten. Det observerade svaret bedöms inte som T10/omgång 1 och leder inte till ett fynd om assistentens regelbesked.
- **Nästa steg:** Kontrollera att endast ”Redo” syns efter **Nytt ärende**, och skicka därefter exakt T10-frågan. Planerad T10/omgång 1 står kvar som **Ej kört**.
