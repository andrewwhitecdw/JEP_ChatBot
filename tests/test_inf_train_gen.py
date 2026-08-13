import unittest


class TestInfTrainGen(unittest.TestCase):
    def test_inner_loop_uses_distinct_index(self):
        with open('src/training/main.py') as f:
            source = f.read()
        start = source.find('def inf_train_gen():')
        end = source.find('\ndef ', start + 1)
        func = source[start:end] if end != -1 else source[start:]
        self.assertIn('for j in xrange(i,i+BATCH_SIZE,1):', func)
        self.assertIn('zip(*lines[j])', func)
        self.assertNotIn('for i in xrange(i,i+BATCH_SIZE,1):', func)
        self.assertNotIn('zip(*lines[i])', func)


if __name__ == '__main__':
