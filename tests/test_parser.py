import os
import sys
import unittest

# parser.py opens a log file in a 'log' directory at import time.
if not os.path.isdir('log'):
    os.makedirs('log')

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from training.parser import grammarParser


class GrammarParserTestCase(unittest.TestCase):
    def test_unpunctuated_with_newline(self):
        self.assertEqual(grammarParser('hello\n'), 'hello')

    def test_unpunctuated_without_newline(self):
        self.assertEqual(grammarParser('hello'), 'hello')

    def test_trailing_punctuation_preserved(self):
        self.assertEqual(grammarParser('hello.\n'), 'hello .')

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(grammarParser('  hello!  \n'), 'hello !')

    def test_empty(self):
        self.assertEqual(grammarParser(''), '')

    def test_mixed_punctuation(self):
        self.assertEqual(grammarParser('hi, how are you?\n'), 'hi , how are you ?')


if __name__ == '__main__':
