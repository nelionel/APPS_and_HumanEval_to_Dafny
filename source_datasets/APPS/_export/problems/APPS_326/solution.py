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
        _SRC = "it = lambda: list(map(int, input().strip().split()))\nINF = float('inf')\n\n\ndef solve():\n    N = int(input())\n    S = []\n    R = []\n    C = []\n    for _ in range(N):\n        s, c = input().strip().split()\n        S.append(s)\n        R.append(s[::-1])\n        C.append(int(c))\n    \n    vis = set()\n    mem = dict()\n\n    def dp(s, p):\n        if (s, p) in mem: return mem[s, p]\n        if s == s[::-1]: return 0\n        if (s, p) in vis: return INF\n\n        ans = INF\n        vis.add((s, p))\n        for i, t in enumerate(S if p else R):\n            if len(t) >= len(s) and t.startswith(s):\n                ans = min(ans, dp(t[len(s):], p ^ 1) + C[i])\n            elif len(s) > len(t) and s.startswith(t):\n                ans = min(ans, dp(s[len(t):], p) + C[i])\n        vis.discard((s, p))\n        mem[s, p] = ans\n        return ans\n        \n    ans = INF\n    for i in range(N):\n        ans = min(ans, dp(S[i], 0) + C[i])\n    return -1 if ans == INF else ans\n\n\ndef __starting_point():\n    ans = solve()\n    print(ans)\n__starting_point()"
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
