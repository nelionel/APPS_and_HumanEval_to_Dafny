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
        _SRC = "t = int(input())\nfor _ in range(t):\n    n, k = list(map(int, input().split()))\n    l = list(map(int, input().split()))\n    \n    d = dict()\n    d[0] = 0\n    for v in l:\n        vv = (k - v) % k\n        if vv:\n            if vv not in d:\n                d[vv] = vv + 1\n            else:\n                d[vv] += k\n    print(max(d.values()))\n\n"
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
