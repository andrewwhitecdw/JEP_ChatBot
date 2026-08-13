from tf_to_uff.parser import decodeData, runtimeLoad


def test_decode_data():
    runtimeLoad({}, ['_undefined', '_START_', 'hello', 'world', 'NULL'])
    assert decodeData([1, 2, 3]) == '_START_ hello world'
    assert decodeData([4, 2, 3]) == 'hello world'
