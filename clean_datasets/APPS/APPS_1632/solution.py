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
        _SRC = "MAX_N = 5001\n\na = [0] * MAX_N;\nraz = [0] * (MAX_N + 10);\ns = [0] * (MAX_N + 10);\n\nn = int(input())\n\na = list(map(int, input().split()))\n\nfor i in range(n):\n    for j in range(n):\n        if a[i] - a[j] > 0:\n            raz[a[i] - a[j]] += 1\n\n\nfor i in range(1, MAX_N + 1):\n     s[i] = s[i - 1] + raz[i]\n     \nans = 0;\n\nfor i in range(1, MAX_N):\n    if raz[i] == 0:\n        continue\n    for j in range(1, MAX_N):\n        if i + j > MAX_N:\n            break\n        if raz[j] == 0:\n            continue\n        ans += raz[i] * raz[j] * (s[MAX_N] - s[i + j])\n\nans = ans * 1.0\nans /= s[MAX_N]\nans /= s[MAX_N]\nans /= s[MAX_N]\n\nprint(ans)"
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
