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
        _SRC = "n, k, q = [int(x) for x in input().split()]\nT = [int(x) for x in input().split()]\nS = set()\nfor i in range(q):\n    t, _id = [int(x) for x in input().split()]\n    if t == 1:\n        m = min(S, default = 0)\n        if len(S) == k:\n            if m < T[_id-1]:\n                S.remove(m)\n                S.add(T[_id-1])\n        else:\n            S.add(T[_id-1])\n    else:\n        print('YES' if T[_id-1] in S else 'NO')\n\n"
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
