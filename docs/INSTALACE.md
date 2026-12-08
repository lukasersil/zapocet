# Instalace

## Co potřebuješ

- Codex v prostředí, které načítá místní skilly a může pracovat se složkou kurzu.
- Přístup ke svým studijním podkladům a právo je pro danou práci používat.
- Pro spuštění přiložených pomocných skriptů Python 3. Skripty používají pouze standardní knihovnu.
- Pro automatickou kontrolu zalomení v PDF nástroj `pdftotext` z balíčku Poppler. Pokud chybí, nech si poradit s instalací pro svůj systém. Vizuální a obsahovou kontrolu to nenahrazuje.

Samotný skill neobsahuje generátor PowerPointu či Wordu. Využívá nástroje a formátové skilly dostupné v tvém prostředí. Pro požadovaný formát si Codex musí nejprve ověřit, že ho umí vytvořit a zkontrolovat. Tento návod se týká místní instalace, ne nahrání do běžného webového chatu.

## Doporučená instalace přes Codex

1. Otevři Codex.
2. Vlož tento pokyn:

   ```text
   Použij $skill-installer a nainstaluj skill zapocet z:
   https://github.com/lukasersil/zapocet/tree/main/skills/zapocet
   Po instalaci mi napiš skutečnou cestu k souboru SKILL.md.
   ```

3. Pokud se tě prostředí zeptá na stažení z GitHubu nebo zápis skillu, povol instalaci tohoto balíčku.
4. V dalším zadání zkus `Použij $zapocet`.
5. Když se skill neobjeví, restartuj Codex a zkontroluj, že instalace proběhla a je v ní `SKILL.md`.

Instalátor umí stáhnout skill z jiného GitHub repozitáře. Codex změny skillů rozpoznává automaticky; při problému doporučuje oficiální dokumentace restart. [Zdroj: OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills#install-curated-skills-for-local-use).

## Ruční instalace bez Git příkazů

1. Otevři [repozitář zapocet](https://github.com/lukasersil/zapocet).
2. Stáhni ZIP repozitáře a rozbal ho.
3. Najdi složku `skills/zapocet`. Kopíruje se tato složka celá, včetně `agents`, `references` a `scripts`.
4. Vlož ji do osobní složky skillů:

   - macOS a Linux: `~/.agents/skills/zapocet`
   - Windows: `%USERPROFILE%\.agents\skills\zapocet`

5. Výsledná cesta má končit `zapocet/SKILL.md`, nikoli `zapocet/zapocet/SKILL.md`.
6. Vyzkoušej `Použij $zapocet`. Pokud se neobjeví, restartuj Codex.

Podporovaná osobní lokace podle aktuální dokumentace je `$HOME/.agents/skills`; pro konkrétní projekt je to `.agents/skills` v jeho složce. [Zdroj: OpenAI, Where Codex loads local skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

Instalátor nebo jiná verze prostředí může používat jinou podporovanou cestu. Pracuj s cestou, kterou ti instalace skutečně vrátí. Nezakládej druhou kopii stejného skillu, pokud už ho máš jinde nainstalovaný.

## Instalace pro jeden projekt

Chceš-li skill zpřístupnit jen ve složce projektu, umísti obsah takto:

```text
Muj_projekt/
└── .agents/
    └── skills/
        └── zapocet/
            ├── SKILL.md
            ├── agents/
            ├── references/
            └── scripts/
```

Neinstaluj současně osobní a projektovou kopii se stejným názvem bez důvodu. Codex je neslučuje a ve výběru se mohou objevit obě. [Zdroj: OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Ověření instalace

V prázdné pracovní složce zadej:

```text
Použij $zapocet. Založ složky pro můj kurz a ukaž,
kam mám vložit zadání a kam napsat kontext.
Nevytvářej zatím finální práci.
```

Měla by vzniknout složka `Podklady`, kontextový soubor a pracovní struktura. Inicializace nemá přepsat už existující soubory. Pokud místo toho chceš pouze probrat požadavky již existující složky, napiš výslovně „zatím pouze analýzu“.

## Aktualizace

Instalace je místní kopie. Nový commit na GitHubu ji automaticky nepřepíše.

```text
Aktualizuj můj nainstalovaný skill zapocet z repozitáře
https://github.com/lukasersil/zapocet.
Nejdřív zjisti jeho skutečnou instalační cestu, zazálohuj ho
a zkontroluj, zda obsahuje moje vlastní úpravy.
Tyto úpravy nepřepisuj bez zachování jejich kopie.
```

Při ruční aktualizaci nejprve ulož starou verzi mimo načítanou složku skillů a pak nahraď celý adresář `zapocet` novou verzí. Studentské složky kurzu se tím nemění. Pokud máš vlastní úpravy, postupuj podle [návodu k editaci](UPRAVY.md).

## Nejčastější problémy

| Problém | Co zkontrolovat |
|---|---|
| Skill se nenačítá | Správná složka, soubor `SKILL.md`, správný název `zapocet`, případně restart. |
| Skill je v seznamu dvakrát | Osobní a projektovou kopii stejného jména. |
| Instalátor odmítá existující složku | Nejdřív zachovej vlastní úpravy a proveď aktualizaci, ne další instalaci vedle. |
| Codex nevidí materiály | Otevřený pracovní prostor a správnou cestu k `Podklady`. |
| Nejde vytvořit PDF nebo PPTX | Dostupné nástroje pro konkrétní formát; skill je sám neinstaluje. |
| Nelze automaticky zkontrolovat PDF | Dostupnost Poppleru a textové vrstvy PDF. Bez extrakce nelze potvrdit výsledek skriptu. |

Ověřeno proti dokumentaci OpenAI dne 8. 12. 2026. Instalační prostředí se může lišit; skutečná cesta a dostupné nástroje mají přednost před příkladem.
