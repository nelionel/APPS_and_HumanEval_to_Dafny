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
        _SRC = "import sys\nsys.setrecursionlimit(10**7)\ninput = sys.stdin.readline\n\nn,x = list(map(int, input().split()))\n\na,p = [1],[1]\nfor i in range(n):\n    a.append(a[i] * 2 + 3)\n    p.append(p[i] * 2 + 1)\n\ndef f(n, x):\n    if n == 0:\n        return 0 if x <= 0 else 1\n    elif x <= 1 + a[n - 1]:\n        return f(n - 1, x - 1)\n    else:\n        return p[n - 1] + 1 + f(n - 1, x - 2 - a[n-1])\n\nprint((f(n, x)))\n"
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
