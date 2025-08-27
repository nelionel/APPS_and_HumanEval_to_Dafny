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
        _SRC = "n,k = map(int, input().split())\nP = list(map(int, input().split()))\ne = []\nfor i in P:\n    e.append((i+1)/2)\ncumsum = [0]*(n+1)\nfor i in range(1,n+1):\n    cumsum[i] = cumsum[i-1]+e[i-1]\nk_sum = cumsum.copy()\nfor i in range(n+1):\n    if i>=k:\n        k_sum[i] -= cumsum[i-k]\nprint(max(k_sum[k-1:]))"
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
