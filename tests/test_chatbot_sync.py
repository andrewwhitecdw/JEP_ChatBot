import os
import re
import unittest

CHATBOT_PATH = os.path.join(
    os.path.dirname(__file__), '..', 'src', 'tf_to_uff', 'chatbot.py'
)


class TestDecoderSynchronization(unittest.TestCase):
    def test_synchronize_before_argmax(self):
        with open(CHATBOT_PATH) as f:
            source = f.read()

        dtoh_idx = source.find('cuda.memcpy_dtoh_async(output_ot, d_ot_ot, stream)')
        sync_idx = source.find('stream.synchronize()')
        argmax_idx = source.find('np.argmax(output_ot)')

        self.assertGreater(dtoh_idx, -1, 'DtoH copy not found')
        self.assertGreater(sync_idx, -1, 'stream.synchronize() not found')
        self.assertGreater(argmax_idx, -1, 'np.argmax not found')
        self.assertGreater(sync_idx, dtoh_idx,
                           'synchronize must follow memcpy_dtoh_async')
        self.assertLess(sync_idx, argmax_idx,
                        'synchronize must precede np.argmax')


