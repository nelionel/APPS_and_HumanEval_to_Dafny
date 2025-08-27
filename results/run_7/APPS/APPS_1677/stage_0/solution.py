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
        _SRC = "d, n, t = 0, int(input()), list(map(int, input().split()))\np = {a: 0 for a in set(t)}\nfor i in range(n):\n    a = t[i]\n    if not a in p: continue\n    p.pop(a)\n    s = t.count(a) - 1\n    if 2 * s < d: continue\n    if s > d: d = s\n    k = i + 1\n    for j in range(k, n):\n        if t[j] == a:\n            for b in set(t[k: j]):\n                if b in p: p[b] += 2\n            k = j + 1\n    for b in set(t[k: n]):\n        if b in p: p[b] += 1\n    for b in p:\n        if p[b] > d: d = p[b]\n        p[b] = 0\nprint(d + 1)"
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
