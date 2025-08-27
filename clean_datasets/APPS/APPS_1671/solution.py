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
        _SRC = "diff=0\nx = int(input())\nl = list(map(int, input().split(' ')))\ns = sum(l)\nk = s//x\nknum = (k+1)*x-s\nkpnum = x - knum\na = knum * [k] + [k+1] * kpnum\na.sort()\nl.sort()\nfor i in range(len(a)):\n    diff += abs(a[i]-l[i])\nprint(int(diff/2))"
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
