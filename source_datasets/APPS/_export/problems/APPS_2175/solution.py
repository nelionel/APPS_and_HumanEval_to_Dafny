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
        _SRC = "n = int(input()) + 1\na = list(map(int, input().split())) + [1 << 50]\nl, p, r = [0] * n, list(range(n)), []\n\nfor i in range(int(input())):\n    t = list(map(int, input().split()))\n    if t[0] == 2:\n        r.append(l[t[1] - 1])\n    else:\n        x = t[1] - 1\n        s, d = [x], t[2]\n        while True:\n            if p[x] != x:\n                x = p[x]\n                s.append(x)\n                continue\n            if l[x] + d < a[x]:\n                l[x] += d\n                break\n            d -= a[x] - l[x]\n            l[x] = a[x]\n            x += 1\n            s.append(x)\n        for j in s:\n            p[j] = x\n        \nprint('\\n'.join(map(str, r)))"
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
