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
        _SRC = "import sys\ninput = sys.stdin.readline\nT = int(input())\nfor _ in range(T):\n    N, K = list(map(int, input().split()))\n    A = [int(a) for a in input().split()]\n    B = [A[i+K]-A[K] for i in range(N-K)]\n    mi = 10**20\n    mx = -1\n    for i in range(N-K):\n        if A[i+K]-A[i] < mi:\n            mi = A[i+K]-A[i]\n            mx = (A[i+K]+A[i]) // 2\n    \n    print(mx)\n"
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
