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
        _SRC = "#!/usr/bin/env python3\n\nOUT = (1, 0, 2, 3)\n\ntry:\n    while True:\n        n, m = map(int, input().split())\n        bus = [[None] * 4 for i in range(n)]\n        cur = 1\n        for row in range(n << 1):\n            if row >= n:\n                i = row - n\n                k = b = 1\n            else:\n                i = row\n                k = 3\n                b = 0\n            for j in range(2):\n                if cur <= m:\n                    bus[i][k * j + b] = cur\n                    cur += 1\n        for i in range(n):\n            for j in range(4):\n                if bus[i][OUT[j]] is not None:\n                    print(bus[i][OUT[j]], end=' ')\n        print()\n\nexcept EOFError:\n    pass\n"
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
