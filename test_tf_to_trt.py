import os
import unittest


class TestTfToTrtLogMessage(unittest.TestCase):
    def test_convert_spelled_correctly(self):
        """The conversion log message must spell 'Convert' correctly."""
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        source_path = os.path.join(repo_root, 'src', 'tf_to_uff', 'tf_to_trt.py')
        with open(source_path, 'r') as f:
            source = f.read()
        self.assertIn("[ChatBot] Convert", source)
        self.assertNotIn("[ChatBot] Covert", source)
        # Ensure the specific print statement uses the corrected spelling.
        self.assertIn("print '[ChatBot] Convert '+sys.argv[1]+' to '+sys.argv[2]", source)


if __name__ == '__main__':
