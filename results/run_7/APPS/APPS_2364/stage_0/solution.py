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
        _SRC = "M = 0x3b800001\nwa = 0;\nn = int(input())\na = list(map(int, input().split()))\nnow = 1\nwa += a[-1]\nfor i in range(n - 1)[::-1]:\n    wa += (now * (n - i - 1) + now * 2) * a[i]\n    wa %= M\n    now *= 2\n    now %= M\nprint(wa % M)\n"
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
