import os
import shutil
import subprocess
import tempfile
import unittest


BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TF_TO_TRT = os.path.join(BASE, 'src', 'tf_to_uff', 'tf_to_trt.py')


def _find_python2():
    for exe in ('python2', 'python2.7', 'python'):
        try:
            out = subprocess.check_output([exe, '--version'], stderr=subprocess.STDOUT)
        except (OSError, subprocess.CalledProcessError):
            continue
        if b'Python 2.' in out:
            return exe
    return None


class TestTfToTrtCLI(unittest.TestCase):
    def test_usage_when_too_few_args(self):
        python2 = _find_python2()
        if python2 is None:
            self.skipTest('Python 2 interpreter not available; tf_to_trt.py is Python 2 only')

        tmpdir = tempfile.mkdtemp()
        try:
            # Stub the heavy optional imports so the usage path can run in isolation.
            for name in ('tensorrt', 'model', 'uff'):
                with open(os.path.join(tmpdir, '{}.py'.format(name)), 'w') as f:
                    f.write('# mock module for CLI test\n')

            env = os.environ.copy()
            env['PYTHONPATH'] = tmpdir + os.pathsep + env.get('PYTHONPATH', '')

            proc = subprocess.Popen(
                [python2, TF_TO_TRT],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=env,
            )
            stdout, stderr = proc.communicate()
            output = (stdout + stderr).decode('utf-8', errors='replace')

            self.assertEqual(proc.returncode, 0)
            self.assertIn('Usage:', output)
            self.assertIn('[TF Model] [TRT Model]', output)
        finally:
            shutil.rmtree(tmpdir)
