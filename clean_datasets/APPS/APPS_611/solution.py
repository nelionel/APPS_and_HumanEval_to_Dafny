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
        _SRC = "n, m = list(map(int, input().split()))\nres = 0\nmx = (n-1)*n//2\nmn = 0\nif n&1:\n    mn = (n//2)*(n//2+1)\nelse:\n    mn = n*n//4\nfor i in range(m):\n    x, d = list(map(int, input().split()))\n    res += x*n\n    if d > 0:\n        res += mx*d\n    else:\n        res += mn*d\nprint('%.10f'%(res/n))\n"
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
