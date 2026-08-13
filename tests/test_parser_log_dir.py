import os
import shutil
import sys
import tempfile
import unittest


class ParserLogDirTest(unittest.TestCase):
    def test_import_creates_log_dir(self):
        tmpdir = tempfile.mkdtemp()
        old_cwd = os.getcwd()
        old_modules = dict(sys.modules)
        try:
            os.chdir(tmpdir)
            sys.path.insert(0, os.path.join(old_cwd, 'src', 'training'))
            if 'parser' in sys.modules:
                del sys.modules['parser']
            import parser
            self.assertTrue(os.path.isdir('log'))
            self.assertTrue(hasattr(parser, 'log'))
        finally:
            os.chdir(old_cwd)
            sys.modules.clear()
            sys.modules.update(old_modules)
            sys.path.pop(0)
