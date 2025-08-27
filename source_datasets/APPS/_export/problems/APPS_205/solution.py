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
        _SRC = "n, k = map(int, input().split())\na = []\ni = 2\nwhile (i * i <= k):\n    if (k % i == 0):\n        a.append([i, 0])\n        while (k % i == 0):\n            a[len(a) - 1][1] += 1\n            k //= i\n    i += 1\nif (k > 1):\n    a.append([k, 1])\nans = 10 ** 20\nfor i in a:\n    cnt = 0\n    x = i[0]\n    while (x <= n):\n        cnt += n // x;\n        x *= i[0]\n    ans = min(ans, cnt // i[1])\nprint(ans)"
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
