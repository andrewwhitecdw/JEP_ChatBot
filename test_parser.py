import os
import unittest

# parser.py opens a log file in ./log at import time.
if not os.path.isdir('log'):
    os.makedirs('log')

import parser


class TestGrammarParser(unittest.TestCase):
    def test_preserves_final_character(self):
        self.assertEqual(parser.grammarParser('hello'), 'hello')
        self.assertEqual(parser.grammarParser('world.'), 'world .')

    def test_strips_whitespace_and_lowercases(self):
        self.assertEqual(parser.grammarParser(' Hello '), 'hello')
        self.assertEqual(parser.grammarParser('  '), '')

    def test_empty_line(self):
        self.assertEqual(parser.grammarParser(''), '')
