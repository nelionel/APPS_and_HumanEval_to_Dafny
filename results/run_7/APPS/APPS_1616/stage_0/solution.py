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
        _SRC = "import sys\n\nMAX = 1_000_005\nlp = [0] * MAX\npr = []\npid = {1: 0}\nfor i in range(2, MAX):\n    if not lp[i]:\n        lp[i] = i\n        pr.append(i)\n        pid[i] = len(pr)\n    for p in pr:\n        if p > lp[i] or i * p >= MAX:\n            break\n        lp[i * p] = p\n\nn = int(input())\na = list(map(int, input().split()))\n\ng = [[] for _ in range(len(pid))]\ne = set()\nfor x in a:\n    f = []\n    while x > 1:\n        p, c = lp[x], 0\n        while lp[x] == p:\n            x //= p\n            c ^= 1\n        if c:\n            f.append(p)\n    if not f:\n        print(1)\n        return\n    f += [1] * (2 - len(f))\n    u, v = pid[f[0]], pid[f[1]]\n    if (u, v) in e or (v, u) in e:\n        print(2)\n        return\n    g[u].append(v)\n    g[v].append(u)\n\ndef bfs(s):\n    d = [-1] * len(pid)\n    d[s] = 0\n    q = [(s, -1)]\n    while q:\n        q2 = []\n        for u, p in q:\n            for v in g[u]:\n                if d[v] != -1:\n                    if v != p:\n                        return d[u] + d[v] + 1\n                else:\n                    d[v] = d[u] + 1\n                    q2.append((v, u))\n        q = q2\n\nans = n + 1\nfor i in range(len(pid)):\n    if i > 0 and pr[i - 1] ** 2 >= MAX:\n        break\n    ans = min(ans, bfs(i) or ans)\nprint(ans if ans <= n else -1)\n"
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
