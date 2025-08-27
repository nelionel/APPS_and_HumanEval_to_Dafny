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
        _SRC = "def dfs(v, root):\n    nonlocal cnt\n    if used[v]:\n        return\n    used[v] = True\n    for j in range(len(G[v])):\n        to = G[v][j]\n        dfs(to, root)\n    if v == root:\n        cnt += 1\n\ncnt = 0\nn, e = map(int, input().split())\nG = [[] for i in range(n)]\nfor i in range(e):\n    a, b = map(lambda x:int(x) - 1, input().split())\n    G[a].append(b)\n    G[b].append(a)\n\nused = [False for i in range(n)]\nfor v in range(n):\n    dfs(v, v)\nprint(2 ** (n - cnt))"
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
