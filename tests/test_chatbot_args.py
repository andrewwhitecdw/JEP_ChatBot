import os
import subprocess
import unittest


class ChatBotArgTest(unittest.TestCase):
    def test_missing_args_exits_nonzero(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        script = os.path.join(root, 'chatbot.py')
        try:
            proc = subprocess.Popen(
                ['python2', script],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
        except OSError:
            self.skipTest('python2 interpreter not available')
        out, err = proc.communicate()
        self.assertEqual(proc.returncode, 1)
        self.assertIn('Usage:', out + err)


