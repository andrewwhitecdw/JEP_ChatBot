import os
import subprocess
import sys
import unittest


CHATBOT_PY = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'chatbot.py',
)


class ChatBotUsageTest(unittest.TestCase):
    def test_no_args_exits_nonzero_and_prints_usage(self):
        proc = subprocess.Popen(
            [sys.executable, CHATBOT_PY],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = proc.communicate()
        output = (stdout + stderr).decode('utf-8', 'replace')
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn('Usage:', output)

    def test_missing_arguments_exits_nonzero(self):
        proc = subprocess.Popen(
            [sys.executable, CHATBOT_PY, 'dummy.pkl'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = proc.communicate()
        output = (stdout + stderr).decode('utf-8', 'replace')
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn('Usage:', output)


if __name__ == '__main__':
    unittest.main()
