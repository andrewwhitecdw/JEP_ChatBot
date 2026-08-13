import os
import shutil
import subprocess
import sys
import tempfile
import unittest


class ParserImportTest(unittest.TestCase):
    def test_import_creates_log_directory(self):
        repo_root = os.path.dirname(os.path.abspath(__file__))
        tmpdir = tempfile.mkdtemp()
        try:
            logdir = os.path.join(tmpdir, "log")
            self.assertFalse(os.path.isdir(logdir))
            env = os.environ.copy()
            env["PYTHONPATH"] = repo_root + os.pathsep + env.get("PYTHONPATH", "")
            proc = subprocess.Popen(
                [sys.executable, "-c", "import parser"],
                cwd=tmpdir,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            _, err = proc.communicate()
            if isinstance(err, bytes):
                err = err.decode("utf-8")
            self.assertEqual(
                proc.returncode, 0,
                "parser import failed when log/ missing: %s" % err,
            )
            self.assertTrue(os.path.isdir(logdir))
        finally:
            shutil.rmtree(tmpdir)


if __name__ == "__main__":
    unittest.main()
