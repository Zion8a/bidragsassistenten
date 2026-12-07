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
