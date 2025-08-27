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
        _SRC = "a, b, c, d = input(), input(), input(), input()\na = a + b[::-1]\nx = \"X\"\nfor i in range(4):\n    if a[i] == x:\n        a = a[:i] + a[i + 1:]\n        break\nc = c + d[::-1]\n\nfor i in range(4):\n    if c[i] == x:\n        c = c[:i] + c[i + 1:]\n        break\nflag = False\nfor i in range(4):\n    if a == c:\n        flag = True\n    c = c[1:] + c[0]\nif flag:\n    print(\"YES\")\nelse:\n    print(\"NO\")"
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
