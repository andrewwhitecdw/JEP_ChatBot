import unittest
from tf_to_uff.parser import grammarParser


class TestGrammarParser(unittest.TestCase):
    def test_preserves_last_character(self):
        self.assertEqual(grammarParser('hello world'), 'hello world')
        self.assertEqual(grammarParser('world'), 'world')

    def test_strips_surrounding_single_space(self):
        self.assertEqual(grammarParser(' hello world '), 'hello world')

    def test_empty_and_whitespace(self):
        self.assertEqual(grammarParser(''), '')
        self.assertEqual(grammarParser(' '), '')

    def test_single_character(self):
        self.assertEqual(grammarParser('a'), 'a')


