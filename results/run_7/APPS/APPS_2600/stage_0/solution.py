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
        _SRC = "t = int(input())\nfor _ in range(t):\n    n,m = list(map(int, input().split()))\n    l = []\n    for _ in range(n):\n        l.append(list(map(int,input().split())))\n    zeroes = [0] * (m + n - 1)\n    ones = [0] * (m + n - 1)\n\n    for i in range(n):\n        for j in range(m):\n            if l[i][j] == 0:\n                zeroes[i + j] += 1\n            else:\n                ones[i + j] += 1\n\n    out = 0\n\n    for i in range((m + n - 1)//2):\n        z = zeroes[i] + zeroes[m + n - 2 - i]\n        o = ones[i] + ones[m + n - 2 - i]\n        out += min(o,z)\n    print(out)\n                       \n"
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
