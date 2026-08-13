import os
import shutil
import sys
import unittest


class ParserImportTest(unittest.TestCase):
    def test_log_dir_created_on_import(self):
        # Simulate a clean checkout: remove any existing log directory.
        if os.path.isdir('log'):
            shutil.rmtree('log')
        self.assertFalse(os.path.isdir('log'))

        # parser.py creates the log file at import time.
        try:
            sys.path.insert(0, 'src/training')
            if 'parser' in sys.modules:
                del sys.modules['parser']
            import parser
            self.assertTrue(os.path.isdir('log'))
            self.assertTrue(any(f.startswith('parser_') for f in os.listdir('log')))
        finally:
            # Clean up so the test is repeatable.
            if os.path.isdir('log'):
                shutil.rmtree('log')


if __name__ == '__main__':
