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
        _SRC = "k, na, nb, nc, ta, tb, tc = list(map(int, input().split()))\nfrom collections import deque\n\na = deque()\nb = deque()\nc = deque()\n\nfor i in range(na):\n        a.append(0)\nfor i in range(nb):\n        b.append(0)\nfor i in range(nc):\n        c.append(0)\n\nt = 0\nfor i in range(k):\n        vr = max(a[0], b[0] - ta, c[0] - (ta + tb))\n        a.popleft()\n        a.append(vr + ta)\n        b.popleft()\n        b.append(vr + tb + ta)\n        c.popleft()\n        c.append(vr + ta + tb + tc)\n        t = vr + ta + tb + tc\nprint(t)\n"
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
