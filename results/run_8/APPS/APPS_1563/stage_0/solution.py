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
        _SRC = "n, m = map(int, input().split())\nc = [0] + list(map(int, input().split()))\nt = {i: set() for i in set(c[1:])}\nfor i in range(m):\n    a, b = map(int, input().split())\n    if c[a] != c[b]:\n        t[c[a]].add(c[b])\n        t[c[b]].add(c[a])\nj, k = c[1], 0\nfor i, s in t.items():\n    l = len(s)\n    if l >= k: \n        if l > k: j, k = i, l\n        elif j > i: j = i\nprint(j)"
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
