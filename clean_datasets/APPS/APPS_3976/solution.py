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
        _SRC = "from collections import defaultdict\n\nn, m, p = map(int, input().split())\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\n\nu = defaultdict(int)\nfor i in b: u[i] += 1\n\nans = []\nfor q in range(p):\n    c = a[q: n: p]\n    if len(c) < m: break\n\n    v = defaultdict(int)\n    for i in c[: m]: v[i] += 1\n\n    d = q + 1\n    if u == v: ans.append(d)\n\n    for j, k in zip(c[: len(c) - m], c[m: ]):\n        v[j] -= 1\n        if v[j] == 0: v.pop(j)\n        v[k] += 1\n\n        d += p\n        if u == v: ans.append(d)\n\nans.sort()\nprint(len(ans))\nprint(' '.join(map(str, ans)))"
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
