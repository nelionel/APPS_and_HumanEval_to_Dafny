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
        _SRC = "3\n\n__import__(\"sys\").setrecursionlimit(10 ** 6)\n\ndef dfs(u, tr, used):\n    used[u] = True\n    ans = 1\n    for v in tr[u]:\n        if not used[v]:\n            ans += dfs(v, tr, used)\n    return ans\n\n\nn, m = list(map(int, input().split()))\nif n != m + 1:\n    print(\"no\")\n    return\n\ntr = [[] for i in range(n)]\nfor i in range(m):\n    a, b = list(map(int, input().split()))\n    a -= 1\n    b -= 1\n    tr[a].append(b)\n    tr[b].append(a)\n\nused = [False] * n\nif dfs(0, tr, used) == n:\n    print(\"yes\")\nelse:\n    print(\"no\")\n"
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
