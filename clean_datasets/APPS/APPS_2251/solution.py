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
        _SRC = "n, m = list(map(int, input().split()))\nmx = [[0x00] * n for i in range(n)]\nused = None\n\ndef dfs(cur, trg, color):\n    if cur == trg:\n        return True\n    if not used[cur]:\n        used[cur] = True\n        for i in range(n):\n            if mx[cur][i] & color:\n                if dfs(i, trg, color):\n                    return True\n    return False\n\nfor i in range(m):\n    a, b, c = [int(s) - 1 for s in input().split()]\n    mx[a][b] |= 1 << c\n    mx[b][a] |= 1 << c\n\nq = int(input())\nfor i in range(q):\n    u, v = [int(s) - 1 for s in input().split()]\n    result = 0\n    for j in range(m):\n        used = [False] * n\n        if dfs(u, v, 1 << j):\n            result += 1\n    print(result)\n"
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
