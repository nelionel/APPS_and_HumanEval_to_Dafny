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
        _SRC = "import math\nn = int(input())\na = list(map(int, input().split()))\nd = {0: 1}\nm = 1\nans = 0\nfor i in a:\n\t#print(\"i=\", i)\n\tdivisors = []\n\tfor j in range(1, min(m, int(math.sqrt(i))) + 1):\n\t\tif i % j == 0:\n\t\t\tk = int(i / j)\n\t\t\tdivisors.append(j)\n\t\t\tif j != k and k <= m:\n\t\t\t\tdivisors.append(k)\n\t#print(\"divisors=\", divisors)\n\tnew_d = {0: 1}\n\tfor j in divisors:\n\t\tans = (ans + d[j - 1]) % 1000000007\n\t\t#print(\"j=\", j, \"ans=\", ans)\n\t\tnew_d[j] = d.get(j, 0) + d[j - 1]\n\t\tif j == m:\n\t\t\tm = m + 1\n\t#print(\"new_d=\", new_d)\n\tfor j in new_d:\n\t\td[j] = new_d[j]\nprint(ans)"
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
