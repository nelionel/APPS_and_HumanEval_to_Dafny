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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn = int(input())\nadj = [[] for i in range(n)]\nfor _ in range(n - 1):\n    u, v = list(map(int, input().split()))\n    adj[u-1].append(v-1)\n    adj[v-1].append(u-1)\n\ndepth = [-1] * n\ndepth[0] = 0\n    \nodd = 0\neven = 1\n\nq = [0]\nwhile q:\n    nex = q.pop()\n    for v in adj[nex]:\n        if depth[v] == -1:\n            depth[v] = depth[nex] + 1\n            if depth[v] & 1:\n                odd += 1\n            else:\n                even += 1\n            q.append(v)\n\nprint(min(odd,even) - 1)\n"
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
