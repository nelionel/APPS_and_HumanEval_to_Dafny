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
        _SRC = "import sys\ninput = sys.stdin.readline\n\noo = 10**20\nn = int(input())\na = list(map(int, input().split()))\nadj = [[] for _ in range(n)]\nfor _ in range(n-1):\n    u, v = [int(i) - 1 for i in input().split()]\n    adj[u].append(v)\n    adj[v].append(u)\nsm = [0] * n\nmx = [-oo] * n\nbest = [-oo] * n\n\ndef dfs(start):\n    stack = [(start, -1)]\n    visit = [False] * n\n    while stack:\n        u, p = stack[-1]\n        if not visit[u]:\n            for v in adj[u]:\n                if v != p:\n                    stack.append((v, u))\n            visit[u] = True\n        else:\n            x = [-oo] * 3\n            for v in adj[u]:\n                if v != p:\n                    sm[u] += sm[v]\n                    mx[u] = max(mx[u], mx[v])\n                    best[u] = max(best[u], best[v])\n                    x[0] = mx[v]\n                    x.sort()\n            sm[u] += a[u]\n            mx[u] = max(mx[u], sm[u])\n            if x[1] > -oo and x[2] > -oo:\n                cur = x[1] + x[2]\n                best[u] = max(best[u], cur)\n            stack.pop()\n\ndfs(0)\nans = max(best)\nif ans <= -oo:\n    print('Impossible')\nelse:\n    print(ans)"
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
