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
        _SRC = "n = int(input())\n\nm = 6\narr = []\nfor i in range(n):\n    arr.append(input())\n    \nfor i in range(n - 1):\n    for j in range(i + 1, n):\n        d = 0\n        for z in range(6):\n            if arr[i][z] != arr[j][z]:\n                d += 1\n                \n        if d == 6:\n            m = min(m, 2)\n        elif d == 5:\n            m = min(m, 2)\n        elif d == 4:\n            m = min(m, 1)\n        elif d == 3:\n            m = min(m, 1)\n        else:\n            m = 0\n            \nprint(m)"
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
