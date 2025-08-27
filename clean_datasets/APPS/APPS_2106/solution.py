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
        _SRC = "n, k = map(int, input().split())\nl, a = list(map(int, input().split())), list(map(int, input().split()))\nv, t, s = 0, 0, sum(l)\nfor i in range(n):\n    l[i] -= a[i]\nL, A = [l[0]], [a[0]]\nfor i in range(1, n):\n    if a[i] <= A[-1]: L[-1] += l[i]\n    else:\n        A.append(a[i])\n        L.append(l[i])\nfor i in range(len(A)):\n    d = L[i] - v\n    if d > 0:\n        u = (d - 1) // A[i] + 1\n        v += u * A[i]\n        t += u * k\n    v -= L[i]\nprint(t + s)"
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
