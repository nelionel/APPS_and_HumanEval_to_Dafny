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
        _SRC = "n, m, k, x, y = list(map(int, input().split()))\n\nans = [[0] * m for x in range(n)]\n\nonebig = (2*n-2)*m or m\n\noo = k // onebig\n\nfor i in range(n):\n    for j in range(m):\n        if i == 0 or i == n-1:\n            ans[i][j] += oo\n            k -= oo\n        else:\n            ans[i][j] += 2*oo\n            k -= 2*oo\n\nfrom itertools import chain\n\nfor i in chain(list(range(n)), list(range(n-2, 0, -1))):\n    if not k:\n        break\n    for j in range(m):\n        if not k:\n            break\n        ans[i][j] += 1\n        k -= 1\n\n_max = max(list(map(max, ans)))\n_min = min(list(map(min, ans)))\n_ans = ans[x-1][y-1]\n\n\nprint(_max, _min, _ans)\n"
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
