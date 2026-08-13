import unittest


class TestParserSyntax(unittest.TestCase):
    def test_no_tab_error(self):
        """Importing parser.py must not raise TabError on Python 3."""
        from tf_to_uff import parser  # noqa: F401


if __name__ == '__main__':
