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
        _SRC = "n, k = list(map(int,input().split()))\nL = list(map(int,input().split()))\ni = 0\np = 0\nz = 1\nR = [0 for _ in range(k)]\nwhile i<n:\n    R[p] += L[n-1-i]\n    p = p + z\n    i+=1\n    if p == k or p == -1:\n        z = z*(-1)\n        if p == k:\n            p = p - 1\n        else:\n            p = p + 1\nprint(max(R))\n\n"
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
