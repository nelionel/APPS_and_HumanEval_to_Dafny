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
        _SRC = "A, B, C = list(map(int, input().split()))\n\ng = min(A//3,B//2,C//2)\n\nA -= g*3\nB -= g*2\nC -= g*2\n\nL = [0,0,1,2,0,2,1]\ndef calc(today, x):\n    if x[L[today]] == 0:\n        return 0\n    y = [xx for xx in x]\n    y[L[today]] -= 1\n    return calc((today+1)%7, y) + 1\n\nma = 0\nfor i in range(7):\n    ma = max(ma, calc(i, [A,B,C]))\n\nprint(ma+g*7)\n"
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
