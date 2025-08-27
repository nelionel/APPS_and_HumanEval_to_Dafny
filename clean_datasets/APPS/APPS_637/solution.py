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
        _SRC = "n = int(input())\nx = list(map(int, input().split()))\nd = None\ns = 1\nc = x[0]\nfor i in range(1, n):\n    if x[i] == c:\n        s += 1\n    else:\n        if d is None:\n            d = s\n        else:\n            if (s != d):\n                print(\"NO\")\n                break\n        s = 1\n        c = x[i]\nelse:\n    if (d is None) or (s == d):\n        print(\"YES\")\n    else:\n        print(\"NO\")\n"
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
