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
        _SRC = "from collections import deque\n\nn, b = map(int, input().split())\n\nq = deque()\nfor _ in range(n):\n    t, d = map(int, input().split())\n    while q and q[0] <= t:\n        q.popleft()\n    if len(q) == b + 1:\n        print(-1, end = ' ')\n    else:\n        if q:\n            t = q[-1]\n        print(t + d, end = ' ')\n        q.append(t + d)\n"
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
