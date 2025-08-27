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
        _SRC = "def solve(x, y, p, q):\n    if p == 0: return 0 if x == 0 else -1\n    pp = (x - 1) // p + 1 if p != 0 else 0\n    L = max((y - 1) // q + 1, pp) - 1\n    L = max(L, -1)\n    z = y - x\n    INF = L + 10 ** 10\n    R = INF\n    while R - L > 1:\n        M = (L + R) >> 1\n        cur = q * M\n        curp = p * M\n        curz = cur - curp\n        dl = cur - y\n        if curp >= x and curz >= z:\n            R = M\n        else:\n            L = M\n        #print(L, R)\n    if R == INF:\n        return -1\n    return R * q - y\n\nread = lambda: map(int, input().split())\nt = int(input())\nfor i in range(t):\n    x, y, p, q = read()\n    print(solve(x, y, p, q))"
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
