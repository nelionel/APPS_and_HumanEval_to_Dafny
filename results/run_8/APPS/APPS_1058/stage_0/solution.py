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
        _SRC = "n=int(input())\nmv = 10**9\nf = [0 for i in range(4)]\nadj = [[i == j for j in range(4)] for i in range(4)]\nw = [0 for i in range(4)]\nfor _ in range(n):\n a,v,b=map(int,input().split())\n a-=1\n b-=1\n if a!=b: mv = min(mv, v)\n f[a]^=1\n f[b]^=1\n w[a] += v\n adj[a][b] = adj[b][a] = True\nfor k in range(4):\n for i in range(4):\n  for j in range(4):\n   if adj[i][k] and adj[k][j]: adj[i][j] = True\nif all(adj[0]) and all(f):\n print(sum(w) - mv)\nelse:\n print(max(sum(w[j] for j in range(4) if adj[i][j]) for i in range(4)))"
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
