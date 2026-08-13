#!/usr/bin/env python3
"""Static check that prepareBuffer does not create or destroy an IExecutionContext."""

import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src" / "tensorNet.cpp"

def _function_body(code, signature):
    start = code.find(signature)
    if start < 0:
        return None
    brace = code.find("{", start)
    depth = 0
    for i in range(brace, len(code)):
        if code[i] == "{":
            depth += 1
        elif code[i] == "}":
            depth -= 1
            if depth == 0:
                return code[brace + 1 : i]
    return None

def main():
    code = SRC.read_text()
    body = _function_body(code, "void prepareBuffer(ICudaEngine* engine)")
    if body is None:
        print("ERROR: prepareBuffer not found")
        return 1
    if "IExecutionContext" in body or "createExecutionContext" in body or "context" in body:
        print("ERROR: prepareBuffer still references IExecutionContext")
        return 1
    print("OK: prepareBuffer does not reference IExecutionContext")
    return 0

if __name__ == "__main__":
    sys.exit(main())
