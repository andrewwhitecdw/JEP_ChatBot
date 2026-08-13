def test_prepare_buffer_no_execution_context():
    with open("src/tensorNet.cpp") as f:
        content = f.read()
    assert content.count("createExecutionContext") == 1, "only inference should allocate IExecutionContext"

if __name__ == "__main__":
    test_prepare_buffer_no_execution_context()
