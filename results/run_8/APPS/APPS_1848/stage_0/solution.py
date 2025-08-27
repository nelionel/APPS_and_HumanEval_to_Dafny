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
        _SRC = "from collections import defaultdict\nn = int(input())\nA = [int(x) for x in input().split()]\nD = defaultdict(int)\nfor a in A: D[a] += 1\nS = set(D.keys())\nans = len(S) - 1\nwhile S:\n    for k in D:\n        D[k] -= 1\n        if D[k] <= 0 and k in S:\n            S.remove(k)\n    ans += len(S) - 1\nprint(ans + 1)\n"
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
