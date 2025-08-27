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
        _SRC = "def solve(n, l, s, www, children):\n    ans = 0\n    dp = [{} for _ in range(n)]\n    for v in range(n - 1, -1, -1):\n        cv = children[v]\n        if not cv:\n            dp[v][1] = www[v]\n            continue\n        ans += len(cv) - 1\n        wv = www[v]\n        if wv > s:\n            return -1\n        dv = dp[v]\n        for c in cv:\n            for lc, wc in list(dp[c].items()):\n                if lc == l:\n                    continue\n                wt = wc + wv\n                if wt > s:\n                    continue\n                if lc + 1 not in dv:\n                    dv[lc + 1] = wt\n                else:\n                    dv[lc + 1] = min(dv[lc + 1], wt)\n        if not dv:\n            ans += 1\n            dv[1] = wv\n\n    return ans + 1\n\n\nn, l, s = list(map(int, input().split()))\nwww = list(map(int, input().split()))\nif n == 1:\n    print(-1 if www[0] > s else 1)\n    return\nchildren = [set() for _ in range(n)]\nfor i, p in enumerate(map(int, input().split())):\n    children[p - 1].add(i + 1)\nprint(solve(n, l, s, www, children))\n"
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
