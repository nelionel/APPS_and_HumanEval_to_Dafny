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
        _SRC = "q = int(input())\n\ndef racunaj():\n\ts = []\n\tfor i in range(27):\n\t\td = 2\n\t\tn = 2**i - 1\n\t\tz = 1\n\t\twhile d*d <= n:\n\t\t\tif n % d == 0:\n\t\t\t\tz = n // d\n\t\t\t\tbreak\n\t\t\td += 1\n\t\ts.append(z)\n\treturn s\n\nnajdel = racunaj()\n# print(najdel)\n\nfor _q in range(q):\n\tn = int(input())\n\tz = 1\n\tc = 1\n\twhile z < n:\n\t\tz = 2*z+1\n\t\tc += 1\n\tif z > n:\n\t\tprint(z)\n\telse:\n\t\tprint(najdel[c])"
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
