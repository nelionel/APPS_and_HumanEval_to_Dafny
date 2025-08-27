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
        _SRC = "N = int(input())\n\nT = 0\nX = 0\nY = 0\n\nfor i in range(N):\n    t, x, y = list(map(int, input().split()))\n    dt = t - T\n    dx = abs(X - x)\n    dy = abs(Y - y)\n    dis = dx + dy\n    if dt < dis:\n        print(\"No\")\n        break\n    if (dt - dis) % 2 == 1:\n        print(\"No\")\n        break\n    T = t\n    X = x\n    Y = y\nelse:\n    print(\"Yes\")\n"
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
