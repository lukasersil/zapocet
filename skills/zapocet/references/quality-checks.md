# Kontrola univerzitních výstupů

Čti před finálním exportem a při revizi. Vyber relevantní části podle zadání; checklist nemá rozšiřovat odevzdávanou práci o nepotřebné dokumenty.

## Obsah a zdroje

- Každý povinný bod má konkrétní místo ve výstupu. Doporučený počet stran nebo slidů není zaměněn za povinnost.
- Autor, název kurzu a období souhlasí se zadáním. Identifikátor studenta se nevymýšlí.
- Převzatá tvrzení, citace a vizuály mají dohledatelný zdroj. Zachovej citační normu kurzu. AI asistenta nezaměňuj za zdroj faktického tvrzení.
- Ukázková práce slouží jako vysvětlení úrovně a struktury. Nepřebírej její osobní zkušenosti, výsledky ani fiktivní data jako skutečnost o studentovi.
- Závěr vychází z předchozího rozboru. Vyjádření „nezavedu“ nebo negativní výsledek mohou být platným závěrem, pokud jsou zdůvodněné.
- U praktického případu popiš přesné pořadí kroků, zejména kdy probíhá kontrola či schválení. Návrh přesunu kontroly před provedení akce není důkazem, že tam kontrola již probíhá.
- Časová úspora má uvedený základ. Z odhadu automaticky neodvozuj procenta, roční úsporu ani návratnost. Při měření odděl obsluhu, kontrolu, opravy a případné čekání; souběžné časy bez rozlišení nesčítej.
- Rozliš vlastní zkušenost, odhad, plán měření a skutečný výsledek. Prázdný deník není historickým dokladem praxe.
- Respektuj pravidla kurzu o AI a potřebné přiznání pomoci. Do výstupů nevkládej neveřejné klientské údaje ani zbytečné osobní identifikátory.

## Jazyk a česká typografie

- Oprav shodu, pády, odkazy zájmen, interpunkci, terminologii a nejasné formulace. Ověř, že jazyková úprava nemění význam.
- Zachovej českou diakritiku a správné názvy nástrojů. Model či tarif doplň jen ze zdroje, nikoli podle dnešní nabídky služby.
- Předložky a spojky nesmějí zůstat na koncích řádků. Použij pevné mezery i u slov „pomocí“, „podle“, „před“, „nebo“ či „protože“. Datum a číselnou hodnotu s jednotkou drž pokud možno pohromadě.
- Odstraň jednoslovné zbytky posledních řádků. Zkrať formulaci, změň šířku textu nebo vlož smysluplné ruční zalomení. Text kvůli tomu zbytečně nezmenšuj.
- Kontroluj skutečný export. Pevné mezery ve zdrojovém textu samy o sobě nedokazují správnou sazbu v PDF nebo jiném zobrazení.

### Pomocník pro typografii

Příkazy níže spouštěj z adresáře skillu; pro soubory kurzu použij odpovídající absolutní cesty. Ochrana UTF-8 textu před vložením do dokumentu:

```bash
python3 scripts/czech_typography.py protect --input text.txt --output text_typografie.txt
```

Ochranu lze importovat funkcí `protect_text` a aplikovat na texty v generátoru. Nepouštěj textovou úpravu přímo na binární DOCX/PPTX/PDF.

Kontrola exportovaného PDF vyžaduje místní `pdftotext` z Poppleru:

```bash
python3 scripts/czech_typography.py check-pdf vystup.pdf --report typografie.json
```

Kód `0` znamená, že kontrolovaná slova nebyla na koncích řádků nalezena, `1` znamená nálezy a `2` chybu kontroly. Skript neověřuje gramatiku, překryvy, úplnost ani osamocená obsahová slova. PDF bez textové vrstvy nelze považovat za zkontrolované; nejprve zajisti vhodnou extrakci nebo vizuální kontrolu.

## Podle formátu

- **Prezentace:** požadovaný počet a poměr stran, pořadí, úplné tabulky a diagramy, editovatelný text a případné poznámky. Přílohy umísti na konec, pokud zadání neurčuje jinak. Vložená šablona musí být skutečně čitelná a použitelná, ne jen odkaz na nedodaný soubor. Počet příloh určuj podle zadání, nikoli pevně na dva.
- **Dokument/PDF:** všechny stránky vykresli a prohlédni. Zkontroluj okraje, číslování, nadpisy, tabulky, záhlaví, odkazy a zalomení. Neponechávej prázdné nebo přebytečné stránky po opravách.
- **Výpočty/tabulky:** zkontroluj jednotky, vstupní data, vzorce a přepočet. Vyber důležité výpočty pro nezávislé ověření.
- **Studijní podklady:** pokryj oficiální okruhy a označ vlastní cvičné otázky. Plán přizpůsob skutečnému termínu a času studenta. Není-li termín znám, nepoužívej vymyšlené datum.

## Poslední průchod

Otevři nebo vykresli finální export, nikoli předchozí kandidát. Po změně společného stylu prověř všechny ovlivněné stránky. Zdroj a PDF musejí odpovídat téže verzi. Ověř odkazy na existující soubory a oddělení pracovních kandidátů od výstupů k odevzdání. Zapiš hranice ověření; kontrola v LibreOffice nebo PDF není ruční kontrolou v Microsoft PowerPointu.
