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
        _SRC = "n, m = map(int, input().split())\np, c = list(range(n + 1)), [1] * (n + 1)\nv = [0] + list(map(int, input().split()))\ns, e = 0, [()] * m\nfor i in range(m):\n    x, y = map(int, input().split())\n    e[i] = (x, y, min(v[x], v[y]))\ne.sort(key = lambda x: x[2], reverse = True)\nq = [[i] for i in range(n + 1)]\nfor l, r, v in e:\n    l, r = p[l], p[r]\n    if l == r: continue\n    if len(q[l]) > len(q[r]): l, r = r, l\n    q[r].extend(q[l])\n    for t in q[l]: p[t] = r\n    s += c[l] * c[r] * v\n    c[r] += c[l]\nprint(s * 2 / (n * (n - 1)))"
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
