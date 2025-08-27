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
        _SRC = "import collections\n\nn = int(input())\nA = list(map(int, input().split()))\nS = [0]*n\n\nS[0] = A[0]\nfor i in range(1, n) :\n    S[i] = S[i-1] + A[i]\n\nC = collections.Counter(S)\nmax_val = 0\nfor key in C :\n    max_val = max(max_val, C[key])\nans = n - max_val\nprint(ans)"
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
