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
        _SRC = "import math, re, itertools as it;prime = lambda n: len([i for i in range(2, int(math.sqrt(n) + 1)) if n % i == 0]) == 0;gcd = lambda a, b: gcd(b, a % b) if b else a;fact = lambda x: x * fact(x - 1) if x else 1;bino = lambda n, k: fact(n) / fact(k) / fact(n - k);fib11 = lambda n: 1 if n < 2 else fib11(n - 1) + fib11(n - 2);fib01 = lambda n: 0 if n == 0 else 1 if n == 1 else fib01(n - 1) + fib01(n - 2);sumofd = lambda x: x if x < 10 else sumofd(x // 10) + x % 10\n\nn, m = map(int, input().split(' '))\na = []\ndp = []\nsc = st = sl = 1000000\nfor _ in range(n):\n\ta.append(input())\n\tc = t = l = 1000000\n\tfor i in range(len(a[-1])):\n\t\tif a[-1][i] in '0123456789':\n\t\t\tc = min(c, i, len(a[-1]) - i)\n\t\tif a[-1][i] in '#*&':\n\t\t\tt = min(t, i, len(a[-1]) - i)\n\t\tif 'a' <= a[-1][i] <= 'z':\n\t\t\tl = min(l, i, len(a[-1]) - i)\n\t'''if c == t == 1000000 or c == l == 1000000 or l == t == 1000000:\n\t\tif c == t == 1000000:\n\t\t\tsl = 0\n\t\tif c == l == 1000000:\n\t\t\tst = 0\n\t\tif l == t == 1000000:\n\t\t\tsc = 0\n\t\tcontinue'''\n\tdp.append([c, t, l])\nmm = 1000000\nkk = it.permutations(list(range(n)), 3)\nfor i in kk:\n\tmm = min(mm, dp[i[0]][0] + dp[i[1]][1] + dp[i[2]][2])\nprint(mm)"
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
