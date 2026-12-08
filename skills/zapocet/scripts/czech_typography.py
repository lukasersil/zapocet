#!/usr/bin/env python3
"""Protect Czech text with nonbreaking spaces and inspect PDF line endings."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

NBSP = '\u00a0'
PROTECTED_WORDS = frozenset('''
a i ani či nebo anebo ale avšak však nýbrž že aby protože jelikož když pokud
jestliže zda než jako přestože zatímco dokud s z v k u o na do od po pro za ze
ve ke se bez při před přes pod nad mezi proti kolem kvůli podle vedle skrze
mimo vůči díky ohledně během včetně namísto pomocí prostřednictvím oproti
vyjma kromě navzdory napříč vně uvnitř neboť takže čili neboli jenže jestli
ačkoli ačkoliv přičemž jakmile kdyby byť ač leč dokonce leda
'''.split())
WORDS = '|'.join(re.escape(w) for w in sorted(PROTECTED_WORDS, key=len, reverse=True))
GLUE = re.compile(r'(?<!\w)(' + WORDS + r')[ \t]+(?=\S)', re.IGNORECASE)
DATE = re.compile(r'\b(\d{1,2})\.[ \t]+(\d{1,2})\.[ \t]+(\d{4})\b')
UNIT = re.compile(r'\b(\d+(?:[,.]\d+)?)[ \t]+(?=(?:%|Kč\b|EUR\b|CZK\b|hodin\w*\b|minut\w*\b|týdn\w*\b|stran\w*\b))')


def protect_text(text):
    """Keep deliberate paragraph/line breaks; protect only horizontal spaces."""
    text = GLUE.sub(lambda m: m.group(1) + NBSP, text)
    text = DATE.sub(lambda m: f'{m[1]}.{NBSP}{m[2]}.{NBSP}{m[3]}', text)
    return UNIT.sub(lambda m: m[1] + NBSP, text)


def inspect_bbox(xml):
    root = ET.fromstring(xml)
    pages = [el for el in root.iter() if el.tag.rsplit('}', 1)[-1] == 'page']
    findings, empty_pages = [], []
    line_count = 0
    for number, page in enumerate(pages, 1):
        page_lines = 0
        for line in page.iter():
            if line.tag.rsplit('}', 1)[-1] != 'line':
                continue
            words = [''.join(word.itertext()) for word in line
                     if word.tag.rsplit('}', 1)[-1] == 'word']
            if not words:
                continue
            page_lines += 1
            line_count += 1
            # Some extractors preserve NBSP inside one word element.
            last = re.split(r'\s+', words[-1].strip())[-1]
            last = re.sub(r'[^\w]+$', '', last).casefold()
            if last in PROTECTED_WORDS:
                findings.append({'page': number, 'line': ' '.join(words),
                                 'last_word': last, 'y_min': line.get('yMin')})
        if not page_lines:
            empty_pages.append(number)
    return {'page_count': len(pages), 'lines_checked': line_count,
            'pages_without_text': empty_pages, 'findings': findings,
            'passed': bool(pages) and line_count > 0 and not empty_pages and not findings,
            'scope': 'Konce řádků podle textové vrstvy PDF, nikoli jazyková nebo vizuální korektura.'}


def check_pdf(file, executable=None):
    pdf = Path(file).expanduser().resolve()
    if not pdf.is_file():
        raise ValueError(f'PDF neexistuje: {pdf}')
    program = executable or shutil.which('pdftotext')
    if not program:
        raise ValueError('Chybí pdftotext z Poppleru. Bez extrakce nelze potvrdit výsledek.')
    result = subprocess.run([str(program), '-bbox-layout', str(pdf), '-'],
                            capture_output=True, timeout=120, check=False)
    if result.returncode:
        raise ValueError('Extrakce PDF selhala: ' + result.stderr.decode('utf-8', 'replace').strip())
    report = inspect_bbox(result.stdout)
    report['file'] = str(pdf)
    return report


def write_new(path, text, overwrite=False):
    with Path(path).open('w' if overwrite else 'x', encoding='utf-8') as stream:
        stream.write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    protect = sub.add_parser('protect', help='Chránit UTF-8 text před sazbou')
    protect.add_argument('--input', required=True)
    protect.add_argument('--output', help='Bez této volby se vypíše na standardní výstup')
    protect.add_argument('--overwrite', action='store_true')
    check = sub.add_parser('check-pdf', help='Kontrolovat skutečné řádky PDF')
    check.add_argument('pdf')
    check.add_argument('--report')
    check.add_argument('--pdftotext')
    check.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    try:
        if args.command == 'protect':
            text = protect_text(Path(args.input).read_text(encoding='utf-8'))
            if args.output:
                write_new(args.output, text, args.overwrite)
            else:
                sys.stdout.write(text)
            return 0
        report = check_pdf(args.pdf, args.pdftotext)
        text = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
        if args.report:
            write_new(args.report, text, args.overwrite)
        sys.stdout.write(text)
        if not report['page_count'] or report['pages_without_text']:
            return 2
        return 0 if report['passed'] else 1
    except (OSError, ValueError, ET.ParseError, subprocess.SubprocessError) as error:
        print(json.dumps({'error': str(error), 'passed': False}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
