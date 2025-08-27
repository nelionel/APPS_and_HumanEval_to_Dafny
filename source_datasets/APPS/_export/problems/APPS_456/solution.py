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
        _SRC = "from sys import *\nn = int(input())\na = input()\ns = 0\ni = 0\nwhile i <= n-1:\n    if s == 0:\n        if a[i:i+3] == 'ogo':\n            s = 1\n            print('***', end = '')\n            i+=3\n        else:\n            print(a[i], end = '')\n            i += 1\n            \n    else:\n        if a[i:i+2] == 'go':\n            i += 2\n        else:\n            s = 0"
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
