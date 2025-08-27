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
        _SRC = "n, k = list(map(int, input().split()))\na = []\nfor i in range(n):\n    a.append(input())\ns = input()\nkmn = 1\nkmx = 0\nfor i in range(n):\n    if (len(a[i]) < len(s)):\n        kmn += 1\n        kmx += 1\n    elif (len(a[i]) == len(s)):\n        kmx += 1\nprint((kmn - 1) // k * 5 + kmn, (kmx - 1) // k * 5 + kmx)\n"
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
