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
        _SRC = "def f(n):\n    Ans = []\n    d = 2\n    while d * d <= n:\n        if n % d == 0:\n            Ans.append(d)\n            n //= d\n        else:\n            d += 1\n    if n > 1:\n        Ans.append(n)\n    return Ans\n\n\nn, k = list(map(int, input().split()))\narr = list(map(int, input().split()))\n\nm = {}\nc = 0\nfor i in arr:\n    r = {}\n    d = 2\n    while d * d <= i:\n        if i % d == 0:\n            r[d] = (r.get(d, 0) + 1) % k\n            i //= d\n        else:\n            d += 1\n    if i > 1:\n        r[i] = (r.get(i, 0) + 1) % k\n    r = tuple([x for x in list(r.items()) if x[1]])\n    r2 = tuple([(x[0], k - x[1]) for x in r])\n    c += m.get(r2, 0)\n    m[r] = m.get(r, 0) + 1\nprint(c)\n"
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
