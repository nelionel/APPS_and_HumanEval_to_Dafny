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
        _SRC = "def iswis(a):\n\treturn a % 400 == 0 or (a%100!= 0 and a %4==0)\n\nn = int(input())\nwis = iswis(n)\nfr = 0;\nn += 1\nif (wis):\n\tfr += 1\nfr += 1\nwhile (iswis(n) != wis or fr != 0):\n\tif (iswis(n)):\n\t\tfr += 1\n\tfr += 1\n\tfr %= 7\n\tn += 1\nprint(n)"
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
