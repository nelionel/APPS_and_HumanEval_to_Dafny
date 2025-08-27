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
        _SRC = "3\n\nn = int(input())\nl = []\nr = []\nfor i in range(n):\n    a, b = list(map(int, input().split()))\n    l.append(a)\n    r.append(b)\n\nL = sum(l)\nR = sum(r)\nmx = abs(L - R)\nk = 0\nfor i in range(n):\n    Lp = L - l[i] + r[i]\n    Rp = R - r[i] + l[i]\n    if abs(Lp - Rp) > mx:\n        mx = abs(Lp - Rp)\n        k = i + 1\n\nprint(k)\n"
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
