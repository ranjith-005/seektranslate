# agents/executor.py
import io
import contextlib

import io
import contextlib

def execute_python_code(code: str):
    try:
        exec_globals = {}
        with io.StringIO() as buf, contextlib.redirect_stdout(buf):
            exec(code, exec_globals)
            return buf.getvalue()
    except Exception as e:
        return f"Error: {str(e)}"

