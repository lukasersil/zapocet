"""Portable regression checks for the two bundled standard-library helpers."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills' / 'zapocet' / 'scripts'


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


workspace = load('init_course')
typography = load('czech_typography')


class WorkspaceTests(unittest.TestCase):
    def test_dry_run_does_not_create_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'Nový kurz'
            result = workspace.initialize(path, dry_run=True)
            self.assertFalse(path.exists())
            self.assertEqual(len(result['created_directories']), 6)

    def test_second_run_preserves_student_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'Kurz'
            workspace.initialize(path)
            context = path / 'Kontext_studenta.txt'
            source = path / 'Podklady' / 'zadani.txt'
            context.write_text('Vlastní kontext studenta.', encoding='utf-8')
            source.write_text('Originální zadání.', encoding='utf-8')
            result = workspace.initialize(path)
            self.assertFalse(result['created_files'])
            self.assertEqual(context.read_text(encoding='utf-8'), 'Vlastní kontext studenta.')
            self.assertEqual(source.read_text(encoding='utf-8'), 'Originální zadání.')

    def test_conflicting_path_is_rejected_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / 'Podklady').write_text('Nejde o složku.', encoding='utf-8')
            with self.assertRaises(ValueError):
                workspace.initialize(path)
            self.assertFalse((path / 'Kontext_studenta.txt').exists())


class TypographyTests(unittest.TestCase):
    def test_protects_secondary_prepositions_and_preserves_paragraphs(self):
        text = 'V kurzu pracuji pomocí AI a podle podkladů.\n\nDatum 8. 12. 2026, odhad 1 hodina.'
        result = typography.protect_text(text)
        self.assertIn('pomocí\u00a0AI', result)
        self.assertIn('a\u00a0podle\u00a0podkladů', result)
        self.assertIn('8.\u00a012.\u00a02026', result)
        self.assertIn('1\u00a0hodina', result)
        self.assertIn('\n\n', result)
        self.assertEqual(typography.protect_text(result), result)

    def test_reports_preposition_at_rendered_line_end(self):
        xml = '<doc><page><line><word>Pracuji</word><word>pomocí</word></line><line><word>AI</word></line></page></doc>'
        report = typography.inspect_bbox(xml)
        self.assertFalse(report['passed'])
        self.assertEqual(report['findings'][0]['last_word'], 'pomocí')

    def test_accepts_protected_words_in_one_extracted_element(self):
        xml = '<doc xmlns="urn:test"><page><line><word>pomocí\u00a0AI</word></line></page></doc>'
        report = typography.inspect_bbox(xml)
        self.assertTrue(report['passed'])
        self.assertEqual(report['lines_checked'], 1)

    def test_empty_or_image_only_pages_cannot_pass(self):
        self.assertFalse(typography.inspect_bbox('<doc><page/></doc>')['passed'])
        self.assertFalse(typography.inspect_bbox('<doc/>')['passed'])
        mixed = '<doc><page><line><word>Text</word></line></page><page/></doc>'
        report = typography.inspect_bbox(mixed)
        self.assertFalse(report['passed'])
        self.assertEqual(report['pages_without_text'], [2])

    def test_cli_will_not_overwrite_existing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'text.txt'
            target = Path(tmp) / 'hotovo.txt'
            source.write_text('pomocí AI', encoding='utf-8')
            target.write_text('Zachovat.', encoding='utf-8')
            proc = subprocess.run([sys.executable, str(SCRIPTS / 'czech_typography.py'),
                                   'protect', '--input', str(source), '--output', str(target)],
                                  capture_output=True, check=False)
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(target.read_text(encoding='utf-8'), 'Zachovat.')


if __name__ == '__main__':
    unittest.main()
