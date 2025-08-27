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
        _SRC = "n, a, b = map(int,input().split())\nif a>1 and b>1: print(\"NO\"); return\nif 2<=n<=3 and a == b == 1: print(\"NO\"); return\nprint(\"YES\")\n\nif b == 1:\n    adj = [[0]*n for i in range(n)]\n    conn = n\n    for i in range(n):\n        if conn == a: break\n        adj[i][i+1] = adj[i+1][i] = 1\n        conn-= 1\n        if conn == a: break\nelif a == 1:\n    adj = [[1]*n for i in range(n)]\n    conn = n\n    for i in range(n): adj[i][i] = 0\n    for i in range(n):\n        if conn == b: break\n        adj[i][i+1] = adj[i+1][i] = 0\n        conn-= 1\n        if conn == b: break\n\nfor row in adj:\n    print(*row, sep='')\n"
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
