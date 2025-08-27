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
        _SRC = "read = lambda: list(map(int, input().split()))\nn = int(input())\na = [input() for i in range(n)]\nf = lambda x: x * (x - 1) // 2\ncnt = 0\nfor i in range(n):\n    k1 = a[i].count('C')\n    k2 = sum(a[j][i] == 'C' for j in range(n))\n    cnt += f(k1) + f(k2)\nprint(cnt)\n"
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
