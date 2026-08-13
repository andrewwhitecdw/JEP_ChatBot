import os
import subprocess
import sys
import unittest


REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
TRAINING_DIR = os.path.join(REPO_ROOT, 'src', 'training')
MAIN_PY = os.path.join(TRAINING_DIR, 'main.py')


class TestParserImport(unittest.TestCase):
    def test_main_py_loads_local_parser(self):
        with open(MAIN_PY) as f:
            source = f.read()
        insert_line = 'sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))'
        import_line = 'import parser as Parser'
        self.assertIn(insert_line, source)
        self.assertLess(source.index(insert_line), source.index(import_line),
                        'Local directory must be added to sys.path before importing parser')

    def test_parser_resolves_to_local_module(self):
        code = '''
import os, sys
sys.path.insert(0, sys.argv[1])
import parser as Parser
print(Parser.__file__)
assert hasattr(Parser, "readCornellPair"), "stdlib parser lacks readCornellPair"
'''
        out = subprocess.check_output([sys.executable, '-c', code.strip(), TRAINING_DIR],
                                      cwd=REPO_ROOT).decode().strip()
        normalized = out.replace(os.sep, '/')
        self.assertTrue(
            normalized.endswith('src/training/parser.py') or
            normalized.endswith('src/training/parser.pyc'),
            'Unexpected parser module location: %s' % out)


