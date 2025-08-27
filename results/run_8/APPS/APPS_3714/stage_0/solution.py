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
        _SRC = "n = int(input())\nw = list(map(int, input().split()))\nw = [x-1 for x in w]\n\nws = sorted(w)\nfor i in range(n):\n\tif i != ws[i]:\n\t\tprint(-1)\n\t\treturn\n\na = []\nvis = [False] * n\nfor i in range(n):\n\tif not vis[i]:\n\t\ta.append(0)\n\t\tj = i\n\t\twhile not vis[j]:\n\t\t\ta[-1] += 1\n\t\t\tvis[j] = True\n\t\t\tj = w[j]\n\ndef gcd(a, b):\n\tif b == 0:\n\t\treturn a\n\treturn gcd(b, a % b)\n\nans = 1\nfor i in a:\n\tif i % 2 == 0:\n\t\ti //= 2\n\tans = ans // gcd(ans, i) * i\nprint(ans)\n"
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
