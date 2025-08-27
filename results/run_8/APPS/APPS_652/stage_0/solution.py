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
        _SRC = "n = int(input())\npoints = [0] * n\nD = {}\nfor i in range(n):\n    points[i] = tuple(int(x) for x in input().split())\n\nfor i in range(n):\n    for j in range(i+1, n):\n        x1, y1 = points[i]\n        x2, y2 = points[j]\n        u, v = x2 - x1, y2 - y1\n        if u < 0 or u == 0 and v < 0:\n            u, v = -u, -v\n        if (u, v) in D:\n            D[(u, v)] += 1\n        else:\n            D[(u, v)] = 1\n\nS = sum(D[i] * (D[i] - 1) // 2 for i in D)\nprint(S // 2)\n                \n"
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
