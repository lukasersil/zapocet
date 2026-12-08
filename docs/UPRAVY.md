# Jak skill upravovat a editovat

## Co patří do kontextu a co do skillu

| Chceš změnit | Kam změna patří |
|---|---|
| Jméno, kurz, zaměstnání, vlastní zkušenost | Do kontextu konkrétního kurzu. |
| Zadání, termín, kritéria nebo šablonu vyučujícího | Do `Podklady`. |
| Jeden odstavec nebo podobu aktuální práce | Do zadání revize daného dokumentu. |
| Obecný opakovatelný postup pro všechny kurzy | Do instrukcí skillu. |
| Chování pomocného skriptu | Do příslušného souboru v `scripts`. |

Studentovy osobní údaje, reálné výsledky a požadavky jednoho kurzu nevkládej do obecného skillu.

## Nejsnazší úprava pomocí Codexu

```text
Použij $skill-creator a uprav můj skill zapocet.
Nejprve zjisti skutečnou cestu nainstalované verze a zazálohuj ji.
Chci tuto obecnou změnu: [přesný popis].
Zachovej ostatní chování, oprav příslušné instrukce nebo skript
a změnu ověř na malém fiktivním příkladu.
```

Pokud se změna týká jen tohoto kurzu, uprav raději jeho kontext. Příklad dobré obecné změny: „Při porovnání verzí zadání vždy zapiš datum a zdroj, pokud jsou uvedené.“ Příklad nevhodné obecné změny: „V každém kurzu napiš, že jsem jednatel firmy XY.“

## Ruční úprava

1. Nech si vypsat skutečnou instalační cestu. Stáhnutý repozitář a nainstalovaná kopie nejsou automaticky stejný soubor.
2. Ulož zálohu mimo složky, ze kterých se skilly načítají, aby nevznikla druhá aktivní kopie.
3. Otevři soubor v textovém editoru a uprav pouze potřebnou část.
4. Ověř změnu na fiktivním nebo anonymizovaném případu.
5. Když se změna neprojeví, restartuj Codex. [Zdroj: OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills#create-a-skill).

### Soubory a jejich význam

| Soubor v `skills/zapocet` | Účel |
|---|---|
| `SKILL.md` | Kdy skill použít a jak má postupovat. |
| `agents/openai.yaml` | Zobrazované jméno, krátký popis a úvodní pokyn. |
| `references/quality-checks.md` | Podrobná pravidla kontroly a korektury. |
| `scripts/init_course.py` | Založení složek bez přepsání existujících souborů. |
| `scripts/czech_typography.py` | Pevné mezery a kontrola konců řádků PDF. |

Na začátku `SKILL.md` zachovej platnou hlavičku:

```yaml
---
name: zapocet
description: "Stručný popis účelu a situací, kdy skill použít."
---
```

Při zásadně odlišné vlastní variantě zvaž nové jméno složky i `name`, aby nebyly dvě různé verze pod stejným názvem. Vlastní styl aktuální práce neřeš přejmenováním skillu.

## Úpravy repozitáře a sdílení s kolegy

1. Na GitHubu si vytvoř vlastní fork, pokud nemáš právo zapisovat do původního repozitáře.
2. Uprav soubory ve svém forku nebo ho stáhni přes Git:

   ```bash
   git clone https://github.com/TVUJ_UCET/zapocet.git
   cd zapocet
   ```

3. Uprav potřebné soubory a zkontroluj rozdíly:

   ```bash
   git diff
   python3 -m unittest discover -s tests -v
   ```

4. Vyzkoušej i chování v Codexu. Technické testy nevědí, zda jsou nové instrukce srozumitelné a vhodné pro kurz.
5. Ulož změnu a pošli ji do svého forku. Chceš-li ji nabídnout všem, otevři pull request do původního repozitáře.
6. Nainstalovanou kopii aktualizuj zvlášť. Samotné `git pull` v pracovním klonu obvykle nezmění jinou instalační složku.

Do commitu nepřidávej složky kurzu, osobní kontext, API klíče, školní dokumenty ani hotové studentské práce. Přiložený `.gitignore` pomáhá, ale před publikací vždy prohlédni seznam změn.

## Testování pomocných skriptů

Následující příkazy se spouštějí z kořene repozitáře. Python testy nevyžadují externí knihovny:

```bash
python3 -m unittest discover -s tests -v
python3 skills/zapocet/scripts/init_course.py --directory ./Zkusebni_kurz --dry-run
```

Režim `--dry-run` nic nezaloží. Pro skutečné založení tuto volbu vynech; existující soubory nemá přepsat.

Ochrana textu před sazbou:

```bash
python3 skills/zapocet/scripts/czech_typography.py protect --input text.txt --output text_typografie.txt
```

Kontrola konkrétního PDF s textovou vrstvou:

```bash
python3 skills/zapocet/scripts/czech_typography.py check-pdf vystup.pdf --report typografie.json
```

Existující soubor skript bez `--overwrite` nepřepíše. U PDF znamená návratový kód `0` kontrolu bez nálezu, `1` nález a `2` chybu nebo nemožnost kontroly. Skript neověřuje gramatiku, překryvy a obsahová kritéria. Ty je nutné zkontrolovat zvlášť.

Pro samostatnou kontrolu hlavičky skillu lze požádat Codex a `$skill-creator` o validaci. Jeho nástroje nejsou součástí tohoto repozitáře.
