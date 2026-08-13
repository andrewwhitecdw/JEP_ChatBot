import unittest
import sys
sys.path.insert(0, 'src')

from tf_to_uff.parser import grammarParser


class TestGrammarParser(unittest.TestCase):
    def test_preserves_last_character(self):
        self.assertEqual(grammarParser('Hello world'), 'hello world')

    def test_strips_whitespace_not_content(self):
        self.assertEqual(grammarParser('  Hello world  '), 'hello world')

