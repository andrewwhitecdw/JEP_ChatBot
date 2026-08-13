import os
import shutil
import sys
import tempfile
import unittest


TRAINING_DIR = os.path.join(os.path.dirname(__file__), '..', 'src', 'training')


class ParserImportTest(unittest.TestCase):
    def test_import_creates_log_directory(self):
        """parser.py can be imported when the log/ directory is missing."""
        original_cwd = os.getcwd()
        tmpdir = tempfile.mkdtemp()
        sys.path.insert(0, TRAINING_DIR)
        try:
            os.chdir(tmpdir)
            if 'parser' in sys.modules:
                del sys.modules['parser']
            import parser

            self.assertTrue(os.path.isdir('log'))
            self.assertTrue(hasattr(parser, 'log'))
        finally:
            os.chdir(original_cwd)
            if TRAINING_DIR in sys.path:
                sys.path.remove(TRAINING_DIR)
            if 'parser' in sys.modules:
                del sys.modules['parser']
            shutil.rmtree(tmpdir, ignore_errors=True)


