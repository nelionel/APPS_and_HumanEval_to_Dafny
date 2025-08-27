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
        _SRC = "def subsolve(a):\n    c = 0\n    m = 0\n    for i in a:\n        c += i\n        if c < 0:\n            c = 0\n        m = max(m, c)\n    return m\ndef solve():\n    n = int(input())\n    a = list(map(int, input().split()))\n    s = 0\n    for i in range(0, n, 2):\n        s += a[i]\n    u = subsolve([a[i] - a[i - 1] for i in range(1, n, 2)])\n    v = subsolve([a[i - 1] - a[i] for i in range(2, n, 2)])\n    print(max(u, v) + s)\nt = int(input())\nfor _ in range(t):\n    solve()"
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
