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
        _SRC = "n = int(input())\n\ndata = []\n\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    data.append([a, b])\n\n\nans  = True\nprev = max(data[0])\nfor i in range(1, n):\n    a, b = data[i]\n    a, b = min(a, b), max(a,b)\n    \n    if a > prev:\n        ans = False\n        break\n\n    if a <= prev < b:\n        prev = a\n        continue\n\n    if prev >= b:\n        prev = b\n\n\nif ans :\n    print(\"YES\")\nelse:\n    print('NO')\n"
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
