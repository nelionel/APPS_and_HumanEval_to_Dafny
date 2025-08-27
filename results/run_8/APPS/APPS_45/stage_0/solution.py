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
        _SRC = "n, k = map(int, input().split())\ndiv = []\ni = 1\nn1 = n\nwhile i * i <= n:\n    if n % i == 0:\n        div.append(i)\n        div.append(n // i)\n    i += 1\ndiv.sort()\nmx = -1\nfor i in range(len(div)):\n    a = div[i] * k * (k + 1) // 2\n    if a <= n:\n        mx = div[i]\nif mx == -1:\n    print(-1)\nelse:\n    for i in range(k - 1):\n        print(mx * (i + 1), end= \" \")\n    print(n - mx * k * (k - 1) // 2)\n\n    "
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
