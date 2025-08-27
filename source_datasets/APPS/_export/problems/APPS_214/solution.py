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
        _SRC = "f = []\nfor i in range(2):\n    f.append(list(input()))\n\n\nanswer = 0\n\nn = len(f[0])\nfor i in range(n):\n    if f[0][i] == f[1][i] == '0' and i + 1 < n:\n        if f[0][i + 1] == '0':\n            answer += 1\n            f[0][i + 1] = 'X'\n        elif f[1][i + 1] == '0':\n            answer += 1\n            f[1][i + 1] = 'X'\n\n    elif (f[1][i] == '0' or f[0][i] == '0') and i + 1 < n and f[0][i + 1] == f[1][i + 1] == '0':\n        answer += 1\n        f[0][i + 1] = f[1][i + 1] = 'X'\n\n\nprint(answer)\n"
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
