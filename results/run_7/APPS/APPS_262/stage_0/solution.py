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
        _SRC = "#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n\ndef func():\n    N = int(input())\n    cells = [0] * N\n\n    if N == 1:\n        return 1\n\n    mx = 0\n    for n in range(N):\n        cells[n] = list(map(int,input().split()))\n        mx = max(mx, sum(cells[n]))\n\n    ans = None\n    for j in range(N):\n        for i in range(N):\n            if cells[j][i] == 0:\n                ans = mx - sum(cells[j])\n                cells[j][i] = ans\n                if ans <= 0:\n                    return -1\n\n    # validation\n    for j in range(N):\n        if sum(cells[j]) != mx:\n            return -1\n    for i in range(N):\n        if mx != sum([cells[j][i] for j in range(N)]):\n            return -1\n    if mx != sum([cells[j][j] for j in range(N)]):\n        return -1\n    if mx != sum([cells[j][N-1-j] for j in range(N)]):\n        return -1\n    \n    return ans\n\nprint(func())\n\n"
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
