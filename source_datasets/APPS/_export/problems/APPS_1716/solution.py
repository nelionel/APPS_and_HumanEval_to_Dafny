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
        _SRC = "N, M, Q = list(map(int, input().split()))\n\ntable = [[0 for _ in range(N+1)] for _ in range(N+1)]\nfor _ in range(M):\n    L, R = list(map(int, input().split()))\n    table[L][R] += 1\n\nfor i in range(N+1):\n    for j in range(N):\n        table[i][j+1] += table[i][j]\nfor i in range(N):\n    for j in range(N+1):\n        table[i+1][j] += table[i][j]\n\nfor _ in range(Q):\n    p, q = list(map(int, input().split()))\n    print((table[q][q] - table[q][p-1] - table[p-1][q] + table[p-1][p-1]))\n\n"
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
