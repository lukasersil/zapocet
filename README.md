# Zápočet

**Český skill pro Codex, který z podkladů kurzu a vlastního kontextu studenta připraví požadované výstupy.**

Pomůže zjistit podmínky, sestavit osnovu, zpracovat portfolio nebo seminární práci a provést obsahovou, jazykovou i typografickou kontrolu. Použitelný je také pro přípravu ke zkoušce. Strukturu a formát vždy určuje konkrétní zadání kurzu.

## Rychlý start

1. **Nainstaluj skill.** Do Codexu vlož:

   ```text
   Použij $skill-installer a nainstaluj skill zapocet z:
   https://github.com/lukasersil/zapocet/tree/main/skills/zapocet
   ```

2. **Otevři samostatnou složku pro kurz.** Nech si založit strukturu:

   ```text
   Použij $zapocet. V této pracovní složce připrav strukturu
   pro kurz [název kurzu], včetně složky Podklady.
   Zatím nevytvářej finální práci.
   ```

3. **Vlož zadání a studijní materiály do `Podklady`.** Doplň `Kontext_studenta.txt` nebo svůj kontext napiš přímo do chatu.

4. **Nejdřív si nech vysvětlit požadavky:**

   ```text
   Použij $zapocet. Projdi Podklady a můj kontext.
   Shrň povinné a doporučené části, termíny a kritéria hodnocení.
   Navrhni osnovu a zeptej se jen na zásadní chybějící údaje.
   Zatím pouze analýzu, bez finálních dokumentů.
   ```

5. **Po doplnění údajů zadej tvorbu:**

   ```text
   Použij $zapocet a vytvoř požadované výstupy podle zadání kurzu.
   Zachovej rozdíl mezi skutečnostmi, odhady a návrhy.
   Zkontroluj kritéria, zdroje, češtinu a sazbu finálního exportu.
   ```

## Co musí připravit student

| Co dodat | Proč je to důležité |
|---|---|
| Přesné zadání a pravidla hodnocení | Skill z nich určí, co se skutečně odevzdává. |
| Sylabus, materiály, případně vzor a šablonu | Udrží obsah ve správném rozsahu a podobě. |
| Název kurzu, autora a známý termín | Zabrání záměně předmětu, jména nebo data. |
| Vlastní kontext a konkrétní zkušenosti | Obecné informace nenahradí osobní reflexi. |
| Skutečná data, pokud je práce vyžaduje | Povinné měření nelze nahradit vymyšlenými čísly. |
| Rozlišení, co je měření, odhad nebo návrh | Výsledná práce nebude předstírat neprovedené pokusy. |
| Pravidla kurzu o AI a citacích | Pomoc i její přiznání se mají řídit zadáním. |

Neznáš-li některou verzi nástroje nebo tarif, napiš „neuvedeno“. Pokud chybí povinný podklad, skill má nejprve říct, co je potřeba doplnit. Zápočet ani známku negarantuje; hodnocení provádí vyučující.

## Návody

- [Instalace krok za krokem, včetně ruční instalace a aktualizací](docs/INSTALACE.md)
- [Co dodat, jak s ním pracovat a jak opravovat výstupy](docs/PRACE_SE_SKILLEM.md)
- [Jak skill měnit, editovat, testovat a sdílet vlastní úpravy](docs/UPRAVY.md)
- [Vzor kontextu studenta](examples/Kontext_studenta.txt)
- [Vlastní instrukce skillu](skills/zapocet/SKILL.md)

## Co vznikne ve složce kurzu

```text
Muj_kurz/
├── Podklady/
├── Kontext_studenta.txt
├── README_zapocet.txt
├── 01_Zadani_a_zdroje/
├── 02_Postup_a_overeni/
├── 03_Obsah_prace/
├── 04_Vystupy/
└── 05_Prilohy/
```

Při pouhém dotazu na podmínky skill soubory nezakládá. Při tvorbě práce uchovává podklady a průběh přípravy. Výstupy mohou být prezentace, textové dokumenty nebo studijní materiály podle zadání a dostupných nástrojů. Pokud jsou dostupní agenti, u většího úkolu rozdělí obsah, zdroje a kontrolu. Bez nich pracuje postupně.

## Co tento repozitář obsahuje

Obecné instrukce skillu, dva pomocné Python skripty, dokumentaci, fiktivní příklad kontextu a testy. Studentská zadání, osobní kontexty ani odevzdávané práce do tohoto veřejného repozitáře nepatří. Repo je distribuční balíček pro místní skill; nejde o plugin publikovaný v katalogu.

Autor: [Lukáš Eršil](https://github.com/lukasersil). Licence: [MIT](LICENSE).
