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
        _SRC = "# 272 D2 A\n\ndef func(p,m,n):\n    w = p\n    while w % m != 0 and w<=n:\n        w += 1\n    if w<= n:\n        return w\n    else:\n        return -1\n\n\n    \nl = input().split()\nn = int(l[0])\nm = int(l[1])\n\nif n % 2 == 0:\n    p = int(n/2)\nelse:\n    p = int(n/2)+1\n\nprint(func(p,m,n))\n"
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
