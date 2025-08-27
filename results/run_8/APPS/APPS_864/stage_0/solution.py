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
        _SRC = "n, k = map(int, input().split())\na = list(map(int, input().split()))\nday = 1\ndef poss(day):\n\tq = 0\n\tmp = dict()\n\tfor el in a:\n\t\tif el not in mp:\n\t\t\tmp[el] = 1\n\t\telse:\n\t\t\tmp[el] += 1\n\tfor el in mp:\n\t\tq += mp[el] // day\n\treturn q >= n\n\nwhile poss(day):\n\tday += 1\n\nprint(day - 1)"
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
