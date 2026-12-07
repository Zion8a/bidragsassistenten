# Starta projektet
Packa upp hela zip-filen på Windows. Projektmappen är den mapp som innehåller README.md och undermapparna app, projekt, test och rapporter. Appen och alla övningsdata är redan med.

## ChatGPT
1. Skapa ett projekt med namnet **Bidragsassistenten – AI-kvalitet**.
2. Öppna projektets inställningar. Klistra in hela texten från PROJEKTINSTRUKTIONER.txt i fältet för projektinstruktioner.
3. Lägg till PROJEKTPLAN.md, STATUS.md, TESTBESKRIVNING.md, Testprotokoll.csv och Assistentunderlag.txt som projektfiler. Dessa fem filer ger projektchatten läget, metodiken, testfallen och reglerna. Vid kodarbete kan du även lägga till de aktuella källfilerna från app eller använda det anslutna repot.
4. Starta en ny chatt i projektet med följande meddelande:

> Börja med M1 i projektplanen. Jag sitter vid min Windows 11-dator. Läs STATUS.md och hjälp mig att starta den lokala appen och genomföra T03 en gång. Berätta vad jag ska spara som testbevis. Vänta på mitt verkliga modellsvar innan vi bedömer utfallet.

## GitHub
Förslaget är ett separat privat repo på Johans konto med namnet **bidragsassistenten**. Vid överlämning fanns ingen verifierad fjärrkopia. Om repot redan har skapats eller fyllts, använd den befintliga kopian.

För en ny uppladdning från Windows med Git och GitHub CLI kan följande köras i PowerShell, i den uppackade mapp som innehåller README.md. Kontrollera med `gh auth status` att rätt konto är inloggat. Vid behov, kör `gh auth login` lokalt. Kommandona nedan avser ett nytt repo och laddar upp projektet som privat.

    git init -b main
    git add .
    git status --short
    git commit -m "Starta arbetsprov för den lokala bidragsassistenten"
    gh repo create bidragsassistenten --private --source=. --remote=origin --push

Ett alternativ är att skapa ett privat repo med en README på github.com och lämna tillbaka dess länk till projektchatten så att en ansluten GitHub-klient kan lägga in startfilerna. Bekräfta att README.md och de fyra undermapparna syns på GitHub efter uppladdningen. GitHub är huvudkopian för ändringar. Uppdatera projektfilerna i ChatGPT när instruktionerna eller testunderlaget ändras.
