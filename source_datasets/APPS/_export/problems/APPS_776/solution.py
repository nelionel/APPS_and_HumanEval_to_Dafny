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
        _SRC = "import math, re, itertools as it;prime = lambda n: len([i for i in range(2, int(math.sqrt(n) + 1)) if n % i == 0]) == 0;gcd = lambda a, b: gcd(b, a % b) if b else a;fact = lambda x: x * fact(x - 1) if x else 1;bino = lambda n, k: fact(n) / fact(k) / fact(n - k);fib11 = lambda n: 1 if n < 2 else fib11(n - 1) + fib11(n - 2);fib01 = lambda n: 0 if n == 0 else 1 if n == 1 else fib01(n - 1) + fib01(n - 2);sumofd = lambda x: x if x < 10 else sumofd(x // 10) + x % 10\n\na, b, c = map(int, input().split())\nm = int(input())\nd = []\nfor i in range(m):\n\ts = input().split()\n\td.append([int(s[0]), 1 if s[1] == 'USB' else 0])\nd.sort()\ni = 0\np = 0\nnn = 0\nwhile i < len(d) and (a or b or c):\n\tf1 = f2 = False\n\tif a and d[i][1]:\n\t\ta -= 1\n\t\tp += d[i][0]\n\t\tf1 = True\n\t\tnn += 1\n\tif b and d[i][1] == 0:\n\t\tb -= 1\n\t\tp += d[i][0]\n\t\tf2 = True\n\t\tnn += 1\n\tif not f1 and not f2:\n\t\tif c:\n\t\t\tc -= 1\n\t\t\tp += d[i][0]\n\t\t\tnn += 1\n\ti += 1\nprint(nn, p)"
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
