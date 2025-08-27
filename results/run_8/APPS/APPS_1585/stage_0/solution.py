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
        _SRC = "X,Y = list(map(int,input().split()))\n#X, 2X, 4X,...,2^(t-1)*X<=Y\u3068\u306a\u308b\u6700\u5927\u306et\n#10^18 \u306f\u3060\u3044\u305f\u30442^60\u3060\u304b\u3089\u5168\u90e8\u8a66\u305b\u305d\u3046\nfor t in range(1,100):\n    if 2**(t-1)*X<=Y:\n        out = t\n    else:\n        break\nprint(out)\n"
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
