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
        _SRC = "n, m = list(map(int, input().split()))\np = list(map(int, input().split()))\nc = list(map(int, input().split()))\nd = int(input())\nk = []\nfor i in range(d):\n    k.append(int(input()))\n\nvis = [False for i in range(m+1)]\nmatch = [-1 for i in range(m+1)]\n\n\ndef dfs(u: int) -> bool:\n    for v in e[u]:\n        if not vis[v]:\n            vis[v] = True\n            if match[v] == -1 or dfs(match[v]):\n                match[v] = u\n                return True\n    return False\n\n\ne = [[] for i in range(5005)]\nfor i in range(n):\n    if i + 1 not in k:\n        e[p[i]].append(c[i])\n\nmex = 0\nans = []\nfor i in range(d - 1, -1, -1):\n    while True:\n        vis = [False for j in range(m+1)]\n        if not dfs(mex):\n            break\n        mex += 1\n    ans.append(mex)\n    e[p[k[i]-1]].append(c[k[i]-1])\n\nfor i in reversed(ans):\n    print(i)\n"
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
