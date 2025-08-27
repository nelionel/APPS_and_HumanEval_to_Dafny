import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "n = int(input())\ns = {1, 7, 9, 10, 11}\nif n < 12:\n\tif n in s:\n\t\tprint(\"NO\")\n\telse:\n\t\tprint(\"YES\")\nelif 12 < n < 30:\n\tprint(\"NO\")\nelif 69 < n < 80:\n\tprint(\"NO\")\nelif 89 < n:\n\tprint(\"NO\")\nelse:\n\tif n % 10 not in {1, 7, 9}:\n\t\tprint(\"YES\")\n\telse: print(\"NO\")"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
