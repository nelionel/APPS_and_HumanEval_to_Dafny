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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\np = list(range(n + 1))\ns = [set() for i in range(n + 1)]\n\ndef find(x):\n    if p[x] != x:\n        p[x] = find(p[x])\n    return p[x]\n\ndef union(x, y, cur):\n    x, y = find(x), find(y)\n    r = 0\n    if len(s[x]) < len(s[y]):\n        x, y = y, x\n    for k in s[y]:\n        r += cur - k in s[x]\n    s[x] |= s[y]\n    s[x].add(cur)\n    p[y] = x\n    return r\n\nprint(sum(union(i, i + 1, a[i]) for i in sorted(range(n), key=lambda i: a[i])))"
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
