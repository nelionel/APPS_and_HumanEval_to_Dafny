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
        _SRC = "N = int(input())\nT, A = map(int, input().split())\nH = list(map(int, input().split()))\n\nhigh = []\nabso = []\nfor i in range(N):\n    high.append(T - (H[i] * 0.006))\n\nn = 0\nwhile n <= N - 1:\n    abso.append(abs(A - high[n]))\n    n += 1\n\nanswer = abso.index(min(abso)) + 1\nprint(answer)"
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
