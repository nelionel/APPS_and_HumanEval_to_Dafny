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
        _SRC = "from random import randint\nimport sys\n\nn, m, p = list(map(int, input().strip().split()))\n\nf = list(map(int, input().strip().split()))\ng = list(map(int, input().strip().split()))\n\nfor i in range(len(f)):\n    if f[i] % p != 0:\n        break\n\nj = 0\nwhile g[j] % p == 0:\n    j += 1\n\nprint(i+j)\n\n\n\n\n"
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
