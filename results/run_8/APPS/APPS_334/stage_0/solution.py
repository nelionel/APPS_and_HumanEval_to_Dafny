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
        _SRC = "a, b = map(int,input().split())\nc, d = map(int,input().split())\nONE = set()\nTWO = set()\nfor i in range(b, 50000, a):\n    ONE.add(i)\nfor i in range(d, 50000, c):\n    TWO.add(i)\n\nopt = 99999\nfor i in ONE:\n    if i in TWO:\n        opt = min(opt, i)\nif opt == 99999:\n    print(-1)\nelse:\n    print(opt)"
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
