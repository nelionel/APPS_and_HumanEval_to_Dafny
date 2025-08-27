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
        _SRC = "import sys\nsys.setrecursionlimit(200000)\n\nn = int(input())\narr = [[] for i in range(n)]\nfor i in range(n - 1):\n    a, b = map(int, input().split())\n    arr[a - 1].append(b - 1)\n    arr[b - 1].append(a - 1)\ns = max([len(p) for p in arr]) + 1\nprint(s)\n\ncolored = [0] * n\ndef dfs(v, c, d):\n    colored[v] = p = c\n    for u in arr[v]:\n        if not colored[u]:\n            c = c + 1 if c < s else 1\n            if c == d:\n                c = c + 1 if c < s else 1\n            dfs(u, c, p)\nif s > 3:\n    dfs(0, 1, 0)\nelse:\n    i = 0\n    c = 1\n    while len(arr[i]) != 1:\n        i += 1\n    for j in range(n):\n        colored[i] = c\n        c = c + 1 if c < s else 1\n        if j < n - 1:\n            i = arr[i][0] if not colored[arr[i][0]] else arr[i][1]\nprint(\" \".join(map(str, colored)))"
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
