#!/usr/bin/env python3
"""Create a course workspace without overwriting existing student files."""
import argparse
import json
from pathlib import Path

DIRECTORIES = (
    'Podklady', '01_Zadani_a_zdroje', '02_Postup_a_overeni',
    '03_Obsah_prace', '04_Vystupy', '05_Prilohy',
)
CONTEXT = '''KONTEXT STUDENTA A KURZU
Vyplňte jen relevantní údaje. Co neznáte, označte jako neuvedené.
Údaje již sdělené v chatu není nutné opakovat.

Kurz, případně kód, univerzita a období:
Jméno autora, případně identifikátor studenta:
Co chcete připravit (analýzu, plán, finální práci, přípravu ke zkoušce):
Kde jsou zadání a podklady:
Termín (pokud ho znáte):
Jazyk a formát podle zadání:
Vaše relevantní studijní nebo pracovní činnosti:

PRO PRAKTICKOU REFLEXI, POKUD JE POŽADOVANÁ
Konkrétní činnost a její četnost:
Původní postup:
Současný postup včetně pořadí akcí a lidské kontroly:
Nástroje, jejich skutečné použití a známé verze či tarify:
Konkrétní přínosy a problémy:
Co jste skutečně měřili a jak:
Co pouze odhadujete:
Návrhy dalších změn (dosud nezavedené):

DALŠÍ INFORMACE
Zdroje nebo odkazy, které smíme použít:
Pravidla kurzu o AI a citacích:
Omezení práce s daty:
Existující vlastní výstupy a rozpracované soubory:
Další preference nebo omezení:
'''
OVERVIEW = '''PRACOVNÍ SLOŽKA KURZU
Podklady: zadání, sylabus, pravidla hodnocení, studijní materiály a ukázky.
Kontext_studenta.txt: kontext autora a požadovaný výsledek.
01_Zadani_a_zdroje: zdroje, požadavky a jejich přiřazení ke stránkám či sekcím.
02_Postup_a_overeni: skutečný postup přípravy, kontroly a případné starší verze.
03_Obsah_prace: upravitelné texty, poznámky a pracovní obsah.
04_Vystupy: jednoznačně označené finální soubory k vlastnímu odevzdání.
05_Prilohy: skutečné přílohy a zřetelně označené návrhy či prázdné šablony.

Prázdné složky nejsou dokladem dokončené práce. Původní podklady zachovejte.
Po dokončení doplňte konkrétní názvy výstupů, výsledky kontrol a kroky pro odevzdání.
'''


def initialize(directory, dry_run=False):
    root = Path(directory).expanduser().resolve()
    directories = [root / name for name in DIRECTORIES]
    files = {root / 'Kontext_studenta.txt': CONTEXT,
             root / 'README_zapocet.txt': OVERVIEW}
    for folder in [root] + directories:
        if folder.exists() and not folder.is_dir():
            raise ValueError(f'Cesta není složka: {folder}')
    for file in files:
        if file.exists() and not file.is_file():
            raise ValueError(f'Cesta není běžný soubor: {file}')
    result = {'root': str(root), 'dry_run': dry_run,
              'created_directories': [], 'created_files': [],
              'preserved_files': []}
    for folder in directories:
        if not folder.exists():
            result['created_directories'].append(str(folder))
            if not dry_run:
                folder.mkdir(parents=True, exist_ok=True)
    for file, text in files.items():
        if file.exists():
            result['preserved_files'].append(str(file))
            continue
        if dry_run:
            result['created_files'].append(str(file))
            continue
        try:
            with file.open('x', encoding='utf-8') as stream:
                stream.write(text)
            result['created_files'].append(str(file))
        except FileExistsError:
            result['preserved_files'].append(str(file))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', required=True, help='Cílová složka kurzu')
    parser.add_argument('--dry-run', action='store_true', help='Pouze zobrazit záměr')
    args = parser.parse_args()
    try:
        print(json.dumps(initialize(args.directory, args.dry_run),
                         ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
