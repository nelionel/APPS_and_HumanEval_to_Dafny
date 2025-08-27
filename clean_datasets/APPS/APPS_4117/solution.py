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
        _SRC = "n = int(input())\nl = list(map(int,input().split()))\ncnt = 0\nfor i in range(0,n-2):\n    for j in range(i+1,n-1):\n        for k in range(j+1,n):\n            x = [l[i],l[j],l[k]]\n            ma = sorted(x)[2]\n            _ma = sorted(x)[0] + sorted(x)[1]\n            if l[i] != l[j] and l[i] != l[k] and l[j] != l[k] and ma < _ma:\n                cnt += 1\nprint(cnt)"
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
