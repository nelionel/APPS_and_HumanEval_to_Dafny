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
        _SRC = "n, m = map(int, input().split())\na = [0] + list(map(int, input().split()))\nb = [0] + [set() for i in range(n) ]\nk = 0\nf = [0] * (n + 1)\nf[1] = a[1]\nfor i in range(n-1):\n    x, y = map(int, input().split())\n    b[x].add(y)\n    b[y].add(x)\n    \nfrom collections import deque\nd = deque()\nd.append(1)\nwhile len(d) > 0:\n    t = d.popleft()\n    if len(b[t]) == 0:\n        if f[t] <= m:\n            k += 1\n    for i in b[t]:\n        b[i].remove(t)\n        if a[i] == 0 and f[t] <= m:\n            f[i] = 0\n        else:    \n            f[i] = f[t] + 1\n        d.append(i)\nprint(k)"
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
