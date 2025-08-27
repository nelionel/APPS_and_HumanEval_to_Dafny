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
        _SRC = "N, I = list(map(int, input().split()))\nA = sorted([int(a) for a in input().split()])\nB = []\nj = 0\nfor i in range(N):\n    if i == 0 or A[i] == A[i-1]:\n        B.append(j)\n    else:\n        j += 1\n        B.append(j)\n\ndef calc(k):\n    K = 1<<k\n    i = 0\n    j = 0\n    ma = 0\n    while j < N:\n        if B[j]-B[i] <= K - 1:\n            ma = max(ma, j-i+1)\n            j += 1\n        else:\n            i += 1\n    return N-ma\n\nans = 10**100\nfor i in range(31):\n    if i * N <= 8 * I:\n        ans = min(ans, calc(i))\n\nprint(ans)\n\n\n"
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
