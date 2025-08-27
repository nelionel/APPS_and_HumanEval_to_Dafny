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
        _SRC = "n = sum(list(map(int, input().split())))\n\nA = [0 for i in range(n)]\n\nDP = [[0 for i in range(3)] for i in range(n)]\n\nfor i in range(3):\n\tfor j in map(int, input().split()):\n\t\tA[j - 1] = i\n\nDP[0] = [A[0] != i for i in range(3)]\n\nfor i in range(1, n):\n\tDP[i][0] = DP[i - 1][0] + (A[i] != 0)\n\tDP[i][1] = min(DP[i - 1][0], DP[i - 1][1]) + (A[i] != 1)\n\tDP[i][2] = min(DP[i - 1]) + (A[i] != 2)\n\nprint(min(DP[n - 1]))"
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
